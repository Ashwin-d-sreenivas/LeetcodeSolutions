class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        flag=-1
        if(len(haystack)<len(needle)):
            return -1
        for i in range(0,len(haystack)-len(needle)+1):
            if haystack[i]==needle[0]:
                
                flag=i
                for j in range(1,len(needle)):
                    if(haystack[i+j]!=needle[j]):
                        flag=-1
            if flag==i:
                break
        
        return flag
