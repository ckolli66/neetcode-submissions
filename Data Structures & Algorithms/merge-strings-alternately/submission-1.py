class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i=0
        result = ""
        l1 = len(word1)
        l2 = len(word2)
        while (i<max(l1,l2)):
            if (i<l1):
                result=result+word1[i]
            if (i<l2):
                result=result+word2[i]
            i+=1
        return result

        