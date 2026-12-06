from typing import List, Optional, Tuple


class Solution:

    def getInput(self) -> List[int]:
        inputFile = "input-test.txt" if self.useTest else "input.txt"
        with open(inputFile, "r") as f:
            return [list(x.strip()) for x in f.readlines()]

    def __init__(self, useTest: Optional[bool] = False) -> None:

        self.useTest = useTest
        self.map = self.getInput()
        self.H = len(self.map)
        self.W = len(self.map[0])
        self.L = min(self.H, self.W)

    def isSquare(
        self, tl: Tuple[int], tr: Tuple[int], bl: Tuple[int], br: Tuple[int]
    ) -> bool:

        if not (
            0 <= tl[0] < self.W
            and 0 <= tr[0] < self.W
            and 0 <= bl[0] < self.W
            and 0 <= br[0] < self.W
        ) or not (
            0 <= tl[1] < self.H
            and 0 <= tr[1] < self.H
            and 0 <= bl[1] < self.H
            and 0 <= br[1] < self.H
        ):
            return False

        return (
            self.map[tl[1]][tl[0]] == "#"
            and self.map[tr[1]][tr[0]] == "#"
            and self.map[bl[1]][bl[0]] == "#"
            and self.map[br[1]][br[0]] == "#"
        )

    def countSquares(self) -> int:
        ans = 0
        for i in range(1, self.L):
            for x in range(self.W - i):
                for y in range(self.H - i):
                    tl = (x, y)
                    tr = (x, y + i)
                    bl = (x + i, y)
                    br = (x + i, y + i)

                    ans += int(self.isSquare(tl, tr, bl, br))

        return ans

    def getPoints(self, p) -> List[Tuple[int]]:
        x, y = p
        points = []
        for row in range(y, self.H):
            for col in range(x, self.W):
                if x == col and y == row:
                    continue
                if self.map[row][col] == "#":
                    points.append((col, row))
        return points

    def countRotated(self) -> int:
        valid = set()
        allPoints = self.getPoints((0, 0))
        if self.map[0][0] == "#":
            allPoints = [(0, 0)] + allPoints

        for p1 in allPoints:
            x, y = p1
            points = self.getPoints(p1)
            for p2 in points:
                dx, dy = p2[0] - x, p2[1] - y
                p3 = (p2[0] - dy, p2[1] + dx)
                p4 = (p1[0] - dy, p1[1] + dx)

                if self.isSquare(p1, p2, p3, p4):
                    valid.add(tuple(sorted([p1, p2, p3, p4])))
        return len(valid)


if __name__ == "__main__":
    s = Solution()
    print("Day 3 part 1:", s.countSquares())
    print("Day 3 part 2:", s.countRotated())
