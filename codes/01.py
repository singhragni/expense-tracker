

class Solution:
    def isPlaindrom(self,x:int)->bool:
        if x <0:
            return False
        
        original =x
        reveresed_sum = 0
        
        while x >0:
            reveresed_sum = reveresed_sum * 10 + x%10
            x //=10

        return original == reveresed_sum
    


sol = Solution()
print(sol.isPlaindrom(121))

