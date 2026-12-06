from typing import List, Optional, Tuple
from collections import Counter


class Solution:

    def getInput(self) -> List[int]:
        inputFile = "input-test.txt" if self.useTest else "input.txt"
        with open(inputFile, "r") as f:
            return [int(x.strip()) for x in f.readlines()]

    def __init__(self, useTest: Optional[bool] = False) -> None:

        self.useTest = useTest
        self.ids = self.getInput()
        self.most, self.least = self.getIds()

    def getIds(self) -> Tuple[int]:
        counts = Counter(self.ids)
        sorted_id = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        top3 = sorted_id[:3]
        bottom3 = sorted_id[len(sorted_id) - 3 : len(sorted_id)]
        most = least = 1
        for num, _ in top3:
            most *= num
        for num, _ in bottom3:
            least *= num
        return most, least

    def getMostCommon(self):
        return self.most

    def getLeastCommon(self):
        return self.least


if __name__ == "__main__":
    s = Solution(True)

    print("Day 1 part 1:", s.getMostCommon())
    print("Day 1 part 2:", s.getLeastCommon())
