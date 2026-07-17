class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        seen = set()  # Space: O(n)

        for n in nums: # O(n)
            if n in seen:  # O(1)
                return True
            seen.add(n) # O(1)
        
        return False
