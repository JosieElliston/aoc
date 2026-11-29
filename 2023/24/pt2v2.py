from __future__ import annotations
from dataclasses import dataclass
import math
import os
import timeit

# https://www.desmos.com/calculator/oaqvpuvpvi


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@dataclass(frozen=True)
class Stone:
    x: int
    y: int
    z: int
    xv: int
    yv: int
    zv: int

# stones: list[Stone] = list()
# stone0 = Stone()
# t: int
# for stone in stones:
#     stone0.x + stone0.xv * t ~ stone.x + stone.xv * t
#     stone0.y + stone0.yv * t ~ stone.y + stone.yv * t
#     stone0.z + stone0.zv * t ~ stone.z + stone.zv * t

# stone0.x + stone0.xv * t0 ~ stones[0].x + stones[0].xv * t0
# stone0.y + stone0.yv * t0 ~ stones[0].y + stones[0].yv * t0
# stone0.z + stone0.zv * t0 ~ stones[0].z + stones[0].zv * t0
# stone0.x + stone0.xv * t1 ~ stones[1].x + stones[1].xv * t1
# stone0.y + stone0.yv * t1 ~ stones[1].y + stones[1].yv * t1
# stone0.z + stone0.zv * t1 ~ stones[1].z + stones[1].zv * t1
# stone0.x + stone0.xv * t2 ~ stones[2].x + stones[2].xv * t2
# stone0.y + stone0.yv * t2 ~ stones[2].y + stones[2].yv * t2
# stone0.z + stone0.zv * t2 ~ stones[2].z + stones[2].zv * t2


epsilon = 0.01


@dataclass()
class Solver:
    stones: tuple[Stone, Stone, Stone]
    x: int
    y: int
    z: int
    xv: int
    yv: int
    zv: int
    t0: int
    t1: int
    t2: int
    _loss: float | None

    def __init__(
            self,
            stones: tuple[Stone, Stone, Stone],
            x: int,
            y: int,
            z: int,
            xv: int,
            yv: int,
            zv: int,
            t0: int,
            t1: int,
            t2: int) -> None:
        self.stones = stones
        self.x = x
        self.y = y
        self.z = z
        self.xv = xv
        self.yv = yv
        self.zv = zv
        self.t0 = t0
        self.t1 = t1
        self.t2 = t2
        self._loss = None

    def loss(self) -> float:
        if self._loss is None:
            self._loss = sum((
                ((self.stones[0].x + self.stones[0].xv * self.t0) -
                 (self.x + self.xv * self.t0))**2,
                ((self.stones[0].y + self.stones[0].yv * self.t0) -
                 (self.y + self.yv * self.t0))**2,
                ((self.stones[0].z + self.stones[0].zv * self.t0) -
                 (self.z + self.zv * self.t0))**2,
                ((self.stones[1].x + self.stones[1].xv * self.t1) -
                 (self.x + self.xv * self.t1))**2,
                ((self.stones[1].y + self.stones[1].yv * self.t1) -
                 (self.y + self.yv * self.t1))**2,
                ((self.stones[1].z + self.stones[1].zv * self.t1) -
                 (self.z + self.zv * self.t1))**2,
                ((self.stones[2].x + self.stones[2].xv * self.t2) -
                 (self.x + self.xv * self.t2))**2,
                ((self.stones[2].y + self.stones[2].yv * self.t2) -
                 (self.y + self.yv * self.t2))**2,
                ((self.stones[2].z + self.stones[2].zv * self.t2)
                 - (self.z + self.zv * self.t2))**2))
        return self._loss

    # def dldx(self) -> float:
    #     new = Solver(self.stones, self.x+epsilon, self.y, self.z, self.xv,
    #                  self.yv, self.zv, self.t0, self.t1, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldy(self) -> float:
    #     new = Solver(self.stones, self.x, self.y+epsilon, self.z, self.xv,
    #                  self.yv, self.zv, self.t0, self.t1, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldz(self) -> float:
    #     new = Solver(self.stones, self.x, self.y, self.z+epsilon, self.xv,
    #                  self.yv, self.zv, self.t0, self.t1, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldxv(self) -> float:
    #     new = Solver(self.stones, self.x, self.y, self.z, self.xv+epsilon,
    #                  self.yv, self.zv, self.t0, self.t1, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldyv(self) -> float:
    #     new = Solver(self.stones, self.x, self.y, self.z, self.xv,
    #                  self.yv + epsilon, self.zv, self.t0, self.t1, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldzv(self) -> float:
    #     new = Solver(self.stones, self.x, self.y, self.z, self.xv,
    #                  self.yv, self.zv+epsilon, self.t0, self.t1, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldt0(self) -> float:
    #     new = Solver(self.stones, self.x, self.y, self.z, self.xv, self.yv,
    #                  self.zv, self.t0+epsilon, self.t1, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldt1(self) -> float:
    #     new = Solver(self.stones, self.x, self.y, self.z, self.xv,
    #                  self.yv, self.zv, self.t0, self.t1+epsilon, self.t2)
    #     return (new.loss() - self.loss()) / epsilon

    # def dldt2(self) -> float:
    #     new = Solver(self.stones, self.x, self.y, self.z, self.xv,
    #                  self.yv, self.zv, self.t0, self.t1, self.t2+epsilon)
    #     return (new.loss() - self.loss()) / epsilon

    @staticmethod
    def from_stones(stones: tuple[Stone, Stone, Stone]) -> Solver:
        # x = sum((stone.x for stone in stones)) // 3
        # y = sum((stone.y for stone in stones)) // 3
        # z = sum((stone.z for stone in stones)) // 3
        # xv = sum((stone.xv for stone in stones)) // 3
        # yv = sum((stone.yv for stone in stones)) // 3
        # zv = sum((stone.zv for stone in stones)) // 3
        # t0 = 10**10
        # t1 = 10**10
        # t2 = 10**10
        # desmos starting values
        # https://www.desmos.com/calculator/oaqvpuvpvi
        x = int(1.7254e14)
        y = int(3.4837e14)
        z = int(1.4813e14)
        xv = int(214)
        yv = int(-168)
        zv = int(249)
        t0 = int(1.5459e11)
        t1 = int(4.999e11)
        t2 = int(5.4828e11)
        # almost correct starting values
        # Stone(x=172543224455681, y=348373777394784, z=148125938782240, xv=214, yv=-168, zv=249)
        return Solver(stones, x, y, z, xv, yv, zv, t0, t1, t2)

    def solve(self):
        return self.solve_discrete()
        # return self.solve_gradient_decent()

    def solve_discrete(self) -> Stone:
        steps = 0
        delta = 2**48
        start = timeit.default_timer()
        while True:
            steps += 1
            # if timeit.default_timer() - start > 0.1:
            # start = timeit.default_timer()
            print('steps:', steps)
            print('delta:', delta)
            print(self.loss())
            print('values:', self)
            print()
            for new in [
                Solver(self.stones, self.x+delta, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y+delta, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z+delta, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv+delta,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv+delta, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv+delta, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0+delta, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1+delta, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2+delta),
                Solver(self.stones, self.x-delta, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y-delta, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z-delta, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv-delta,
                       self.yv, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv-delta, self.zv, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv-delta, self.t0, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0-delta, self.t1, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1-delta, self.t2),
                Solver(self.stones, self.x, self.y, self.z, self.xv,
                       self.yv, self.zv, self.t0, self.t1, self.t2-delta),
            ]:
                if new.loss() < self.loss():
                    self = new
                    break
            else:  # no break
                if delta <= 1:
                    break
                delta //= 2
            # self = min(, key=lambda solver: solver.loss())
        print(self)
        ret = Stone(int(self.x), int(self.y), int(self.z),
                    int(self.xv), int(self.yv), int(self.zv))
        print(ret)
        assert self.loss() == 0
        return ret

    # def solve_gradient_decent(self) -> Stone:
    #     learning_rate = 0.0000001

    #     while self.loss() > 0.00001:
    #         print('values:', self)
    #         _dldx = self.dldx()
    #         _dldy = self.dldy()
    #         _dldz = self.dldz()
    #         _dldxv = self.dldxv()
    #         _dldyv = self.dldyv()
    #         _dldzv = self.dldzv()
    #         _dldt0 = self.dldt0()
    #         _dldt1 = self.dldt1()
    #         _dldt2 = self.dldt2()
    #         print('derivatives:', _dldx, _dldy, _dldz, _dldxv,
    #               _dldyv, _dldzv, _dldt0, _dldt1, _dldt2)
    #         self.x -= learning_rate * _dldx
    #         self.y -= learning_rate * _dldy
    #         self.z -= learning_rate * _dldz
    #         self.xv -= learning_rate * _dldxv
    #         self.yv -= learning_rate * _dldyv
    #         self.zv -= learning_rate * _dldzv
    #         self.t0 -= learning_rate * _dldt0
    #         self.t1 -= learning_rate * _dldt1
    #         self.t2 -= learning_rate * _dldt2
    #         assert math.isfinite(self.x)
    #         assert math.isfinite(self.y)
    #         assert math.isfinite(self.z)
    #         assert math.isfinite(self.xv)
    #         assert math.isfinite(self.yv)
    #         assert math.isfinite(self.zv)
    #         assert math.isfinite(self.t0)
    #         assert math.isfinite(self.t1)
    #         assert math.isfinite(self.t2)
    #     print(self)
    #     ret = Stone(int(self.x), int(self.y), int(self.z),
    #                 int(self.xv), int(self.yv), int(self.zv))
    #     print(ret)
    #     return ret


# def dldx(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         -2 * ((stones[0].x + stones[0].xv * t0) -
#               (x + xv * t0)),
#         -2 * ((stones[1].x + stones[1].xv * t1) -
#               (x + xv * t1)),
#         -2 * ((stones[2].x + stones[2].xv * t2) -
#               (x + xv * t2))))


# def dldy(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         -2 * ((stones[0].y + stones[0].yv * t0) -
#               (y + yv * t0)),
#         -2 * ((stones[1].y + stones[1].yv * t1) -
#               (y + yv * t1)),
#         -2 * ((stones[2].y + stones[2].yv * t2) -
#               (y + yv * t2))))


# def dldz(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         -2 * ((stones[0].z + stones[0].zv * t0) -
#               (z + zv * t0)),
#         -2 * ((stones[1].z + stones[1].zv * t1) -
#               (z + zv * t1)),
#         -2 * ((stones[2].z + stones[2].zv * t2) -
#               (z + zv * t2))))


# def dldxv(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         -2 * t0*((stones[0].x + stones[0].xv * t0) -
#                (x + xv * t0)),
#         -2 * t1*((stones[1].x + stones[1].xv * t1) -
#                  (x + xv * t1)),
#         -2 * t2 * ((stones[2].x + stones[2].xv * t2) -
#                    (x + xv * t2))))


# def dldyv(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         -2 * t0*((stones[0].y + stones[0].yv * t0) -
#                (y + yv * t0)),
#         -2 * t1*((stones[1].y + stones[1].yv * t1) -
#                  (y + yv * t1)),
#         -2 * t2 * ((stones[2].y + stones[2].yv * t2) -
#                    (y + yv * t2))))


# def dldzv(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         -2 * t0*((stones[0].z + stones[0].zv * t0) -
#                (z + zv * t0)),
#         -2 * t1*((stones[1].z + stones[1].zv * t1) -
#                  (z + zv * t1)),
#         -2 * t2 * ((stones[2].z + stones[2].zv * t2) -
#                    (z + zv * t2))))


# def dldt0(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         2 * (stones[0].xv - xv)
#         * ((stones[0].x + stones[0].xv * t0) -
#            (x + xv * t0)),
#         2 * (stones[0].yv - yv)
#         * ((stones[0].y + stones[0].yv * t0) -
#            (y + yv * t0))**2,
#         2 * (stones[0].zv - zv)
#         * ((stones[0].z + stones[0].zv * t0) -
#            (z + zv * t0))**2))


# def dldt1(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         2 * (stones[1].xv - xv)
#         * ((stones[1].x + stones[1].xv * t1) -
#            (x + xv * t1)),
#         2 * (stones[1].yv - yv)
#         * ((stones[1].y + stones[1].yv * t1) -
#            (y + yv * t1))**2,
#         2 * (stones[1].zv - zv)
#         * ((stones[1].z + stones[1].zv * t1) -
#            (z + zv * t1))**2))


# def dldt2(
#     stones: tuple[Stone, Stone, Stone],
#     x: float,
#     y: float,
#     z: float,
#     xv: float,
#     yv: float,
#     zv: float,
#     t0: float,
#     t1: float,
#     t2: float
# ) -> float:
#     return sum((
#         2 * (stones[2].xv - xv)
#         * ((stones[2].x + stones[2].xv * t2) -
#            (x + xv * t2)),
#         2 * (stones[2].yv - yv)
#         * ((stones[2].y + stones[2].yv * t2) -
#            (y + yv * t2))**2,
#         2 * (stones[2].zv - zv)
#         * ((stones[2].z + stones[2].zv * t2) -
#            (z + zv * t2))**2))

def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        stones = list()
        for line in f.read().splitlines()[:3]:
            pos_str, vel_str = line.split(' @ ')
            pos_l = [
                int(c)
                for c in pos_str.split(', ')]
            vel_l = [
                int(c)
                for c in vel_str.split(', ')
                if c != '']
            assert len(pos_l) == 3
            assert len(vel_l) == 3
            stones.append(Stone(*pos_l, *vel_l))
            # stones += Stone(*pos_l, *vel_l)
    stones = tuple(stones)
    assert len(stones) == 3
    stone = Solver.from_stones(stones).solve()
    print(stone.x + stone.y + stone.z)
    # 669042940632705 too high


if __name__ == '__main__':
    main()
