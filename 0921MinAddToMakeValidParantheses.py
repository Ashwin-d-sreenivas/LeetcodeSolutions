class Solution(object):
    def minAddToMakeValid(self, s):
        """
        :type s: str
        :rtype: int
        """
        c1=0
        r=[]
        for i in s:
            if i=="(":
                r.append(i)
            elif i==")":
                if len(r)==0:
                    c1+=1
                else:
                    r.pop()
        
        return c1+len(r)
