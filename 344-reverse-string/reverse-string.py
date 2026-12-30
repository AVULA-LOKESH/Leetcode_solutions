class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        def reverse(first,last):
            if first>=last:
                return 
            s[first],s[last]=s[last],s[first]
            reverse(first+1,last-1)
        reverse(0,len(s)-1)                