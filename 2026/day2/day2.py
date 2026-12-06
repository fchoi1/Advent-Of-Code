from typing import List, Optional
from collections import defaultdict, Counter


class Solution:

    def getInput(self) -> List[int]:
        inputFile = "input-test.txt" if self.useTest else "input.txt"
        with open(inputFile, "r") as f:
            return f.readline()

    def __init__(self, useTest: Optional[bool] = False) -> None:

        self.useTest = useTest
        self.path = "r" + self.getInput()
        self.waypoint = "roygbvroygbv"
        self.pairs = self.generatePairs()

    def generatePairs(self):
        pairs = defaultdict(int)
        for i, chr1 in enumerate(self.waypoint):
            for j, chr2 in enumerate(self.waypoint[i + 1 :]):
                key = chr1 + chr2
                if key not in pairs:
                    pairs[chr1 + chr2] = j + 1
        return pairs

    def getTravel(self, travelPath: Optional[str] = None) -> int:

        if not travelPath:
            travelPath = self.path
        N = len(travelPath)
        dist = 0
        for i in range(N - 1):
            key = travelPath[i] + travelPath[i + 1]
            dist += self.pairs[key]

        return dist

    def getTravelShort(self) -> int:
        counts = Counter(self.path)
        newPath = ""
        for chr in "rvbgyo":
            newPath += chr * counts[chr]

        return self.getTravel(newPath)


if __name__ == "__main__":
    s = Solution()

    print("Day 2 part 1:", s.getTravel())
    print("Day 2 part 2:", s.getTravelShort())
