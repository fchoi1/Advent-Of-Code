from typing import List, Optional


class Solution:

    def getInput(self) -> List[int]:
        inputFile = "input-test.txt" if self.useTest else "input.txt"
        with open(inputFile, "r") as f:
            return [x.strip() for x in f.readlines()]

    def __init__(self, useTest: Optional[bool] = False) -> None:

        self.useTest = useTest
        self.barcodes = self.getInput()

    def isValid(self, pattern: dict[int, str], word: str) -> bool:

        preLen = len(pattern)
        for i in range(len(word)):

            idx = i % preLen

            if pattern[idx] == "?":
                pattern[idx] = word[i]

            if pattern[idx] != word[i] and word[i] != "?":
                return False
        return True

    def countPattern(self) -> int:

        return sum(self.processWord(word) for word in self.barcodes)

    def processWord(self, word) -> int:

        # we should only use these colors
        colors = set(word)
        colors.discard("?")

        if len(colors) <= 1:
            return 1

        minPrefix = len(colors)
        for i in range(minPrefix, len(word)):

            prefix = {i: chr for i, chr in enumerate(word[:i])}

            if self.isValid(prefix, word):
                return i

        return len(word)

    def processBarcode(self) -> int:
        word = ""
        for w in self.barcodes:
            word += w

        return self.processWord(word)


if __name__ == "__main__":
    s = Solution(True)
    print("Day 4 part 1:", s.countPattern())
    print("Day 4 part 2:", s.processBarcode())
