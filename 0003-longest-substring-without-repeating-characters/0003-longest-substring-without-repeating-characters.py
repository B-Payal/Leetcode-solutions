class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        used=set()
        maxx=0

        left=0
        for right in range(len(s)):
            while s[right] in used:
                used.remove(s[left])
                left+=1
            used.add(s[right])    
            maxx=max(maxx,right-left+1)
        return maxx    
