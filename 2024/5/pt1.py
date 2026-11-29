from __future__ import annotations
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        rules_str, updates_str = f.read().split('\n\n')
        rules: list[tuple[int, int]] = [
            tuple(map(int, line.split('|')))
            for line in rules_str.splitlines()]  # type: ignore
        updates = [
            list(map(int, line.split(',')))
            for line in updates_str.splitlines()]

    # print(rules)
    # print(updates)

    ret = 0
    for update in updates:
        for (l, r) in rules:
            if l in update and r in update:
                if not update.index(l) < update.index(r):
                    break
        else:  # no break
            # print(update)
            ret += update[len(update)//2]
    print(ret)


if __name__ == '__main__':
    main()
