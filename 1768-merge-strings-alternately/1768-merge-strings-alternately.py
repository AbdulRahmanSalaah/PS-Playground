class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """

        l = 0
        r  = max(len(word1),len(word2))
        ans =[]

        while l<r:
            if l< len(word1):
                ans.append(word1[l])
            if l<len(word2):
                ans.append(word2[l])
            l+=1
    
        return ''.join(ans)
        