class Solution(object):
    def maxDistance(self, arrays):
        """
        :type arrays: List[List[int]]
        :rtype: int
        """
        d=0
        x=0
        y=0
        s=arrays[0][0]
        b=arrays[0][-1]
        for i in range(1,len(arrays)):
            x=abs(b-arrays[i][0])
            y=abs(arrays[i][-1]-s)
            if x>d:
                d=x
            if y>d:
                d=y
            if b<=arrays[i][-1]:
                b=arrays[i][-1]
            if s>=arrays[i][0]:
                s=arrays[i][0]
        
        
        return d
                    
