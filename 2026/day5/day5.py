from typing import List, Optional
from collections import deque


class Solution:

    def getInput(self) -> List[int]:
        inputFile = "input-test.txt" if self.useTest else "input.txt"
        buttons = []
        with open(inputFile, "r") as f:
            line = f.readline()

            raw_buttons = line.split(" ")

            for button in raw_buttons:
                buttons.append(button[1:-1])
            return buttons

    def __init__(self, useTest: Optional[bool] = False) -> None:

        self.useTest = useTest
        self.buttons = self.getInput()
        self.part1 = set()
        self.part2 = set()

    def getPossible(self) -> int:
        self.process(0, 0)
        return sum(self.part1)

    def getAllPossible(self) -> int:
        q = deque([0])

        while q:
            val = q.popleft()
            for button in self.buttons:
                new = self.op(button, val)
                if new in self.part2 or new > 9999:
                    continue

                self.part2.add(new)
                q.append(new)

        return sum(self.part2)

    def process(self, depth: int, val: int) -> None:
        if depth == 3:
            self.part1.add(val)
            return

        for button in self.buttons:
            self.process(depth + 1, self.op(button, val))

    def op(self, op: str, val: int) -> int:
        if op == "oct":
            return int(f"{val:o}")

        elif op == "bksp":
            return int(str(val)[:-1]) if len(str(val)) > 1 else 0

        elif op[0] == "/":
            return val // int(str(op[1:]))

        elif op[0] == "*":
            return val * int(str(op[1:]))

        elif "->" in op:
            return int(str(val).replace(*op.split("->")))

        elif op.isdigit():
            return int(str(val) + op)

        else:
            print("ERROR in OP", op, val)


if __name__ == "__main__":
    s = Solution()
    print("Day 5 part 1:", s.getPossible())
    print("Day 5 part 2:", s.getAllPossible())
