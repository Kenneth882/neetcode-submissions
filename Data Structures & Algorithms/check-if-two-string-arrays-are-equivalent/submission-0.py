class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        res1="".join(word1)
        res2="".join(word2)
        return res1==res2

