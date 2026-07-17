class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:  
        for x in numbers:
            for y in numbers:
                if y <= x:
                    continue
                else:
                    if x + y == target: 
                        return [numbers.index(x)+1, numbers.index(y)+1]
              
                    