from __future__ import annotations
import os
import timeit
# import numpy as np
# from scipy.optimize import linprog
from ortools.linear_solver import pywraplp
from typing import Optional
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def tokens_to_win(
    a_x: int,
    a_y: int,
    b_x: int,
    b_y: int,
    target_x: int,
    target_y: int,
) -> Optional[int]:
    # Create the mip solver with the CP-SAT backend.
    solver = pywraplp.Solver.CreateSolver("SAT")
    assert not (not solver)

    infinity = solver.infinity()
    # x and y are integer non-negative variables.
    a_push = solver.IntVar(0, infinity, "a_push")
    b_push = solver.IntVar(0, infinity, "b_push")

    print("Number of variables =", solver.NumVariables())

    # # x + 7 * y <= 17.5.
    # solver.Add(a_push + 7 * b_push <= 17.5)
    # # x <= 3.5.
    # solver.Add(a_push <= 3.5)
    
    solver.Add(a_push * a_x + b_push * b_x == target_x)
    solver.Add(a_push * a_y + b_push * b_y == target_y)

    print("Number of constraints =", solver.NumConstraints())

    # # Maximize x + 10 * y.
    # solver.Maximize(a_push + 10 * b_push)
    solver.Minimize(3 * a_push + b_push)

    print(f"Solving with {solver.SolverVersion()}")
    status = solver.Solve()
    
    if status == pywraplp.Solver.OPTIMAL:
        print("Solution:")
        print("Objective value =", solver.Objective().Value())
        print("x =", a_push.solution_value())
        print("y =", b_push.solution_value())
    else:
        print("The problem does not have an optimal solution.")

    print("\nAdvanced usage:")
    print(f"Problem solved in {solver.wall_time():d} milliseconds")
    print(f"Problem solved in {solver.iterations():d} iterations")
    print(f"Problem solved in {solver.nodes():d} branch-and-bound nodes")

    # model = pulp.LpProblem('linear_programming', LpMinimize)

    # # get solver
    # solver = getSolver('PULP_CBC_CMD')

    # # declare decision variables
    # a_push = LpVariable('a_push', lowBound=0, cat='Integer')
    # b_push = LpVariable('b_push', lowBound=0, cat='Integer')

    # # declare objective
    # model += 3*a_push + b_push

    # # declare constraints
    # model += a_push * a_x + b_push * b_x == target_x
    # model += a_push * a_y + b_push * b_y == target_y

    # # solve
    # results = model.solve(solver=solver)

    # print results
    # if LpStatus[results] == 'Optimal':
    #     print('The solution is optimal.')
    # else:
    #     print('The solution is not optimal.')
    # print(f'Objective value: z* = {value(model.objective)}')
    # print(f'Solution: a_push* = {value(a_push)}, b_push* = {value(b_push)}')

    # if LpStatus[results] == 'Infeasible':
    #     return None
    # else:
    #     return model.objective

    # results = linprog(
    #     [3, 1],
    #     A_eq=[
    #         [a_x, b_x],
    #         [a_y, b_y],
    #     ],
    #     b_eq=[
    #         target_x, target_y
    #     ],
    #     integrality=1,
    # )
    # if results.status != 0:
    #     # print(f'The solution is not optimal')
    #     return None
    # # else:
    # #     print(f'The solution is optimal')
    # # print(f'Objective value: z* = {results.fun}')
    # # print(f'Solution: a_push* = {results.x[0]}, b_push* = {results.x[1]}')
    # assert results.fun == int(results.fun)
    # return int(results.fun)

    # solver = ortools.linear_solver.pywraplp.Solver.CreateSolver('GLOP')
    # a_push = solver.IntVar(0, solver.infinity(), 'a_push')
    # b_push = solver.IntVar(0, solver.infinity(), 'b_push')
    # # a_x = solver.IntVar(a_x, a_x, 'a_x')
    # # a_y = solver.IntVar(a_y, a_y, 'a_y')
    # # b_x = solver.IntVar(b_x, b_x, 'b_x')
    # # b_y = solver.IntVar(b_y, b_y, 'b_y')
    # # target_x = solver.IntVar(target_x, target_x, 'target_x')
    # # target_y = solver.IntVar(target_y, target_y, 'target_y')
    # solver.Minimize(3 * a_push + b_push)
    # solver.Add(a_push * a_x + b_push * b_x == target_x)
    # solver.Add(a_push * a_y + b_push * b_y == target_y)
    # results = solver.Solve()
    # print(solver)
    # # print(solver.constraints())
    # print(results)
    # for a_push in range(101):
    #     for b_push in range(101):
    #         if (a_push * a_x + b_push * b_x == target_x and
    #             a_push * a_y + b_push * b_y == target_y):
    #             tokens = 3 * a_push + b_push
    #             if ret is None:
    #                 ret = tokens
    #             else:
    #                 ret = min(ret, tokens)


def tokens_to_win_machine(machine: str) -> Optional[int]:
    a, b, target = machine.splitlines()
    # offset = 0
    offset = 10000000000000
    return tokens_to_win(
        int(a.partition('X+')[2].partition(',')[0]),
        int(a.partition('Y+')[2]),
        int(b.partition('X+')[2].partition(',')[0]),
        int(b.partition('Y+')[2]),
        int(target.partition('X=')[2].partition(',')[0])+offset,
        int(target.partition('Y=')[2])+offset)


def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        machines = f.read().split('\n\n')

    ret = 0
    for machine in machines:
        tokens = tokens_to_win_machine(machine)
        if tokens is not None:
            ret += tokens
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
