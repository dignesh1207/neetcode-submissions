from collections import defaultdict

class Solution:
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = defaultdict(list) # O(n) -> Space

        for word in strs: # O(n) -> Time

            key = counter(word)
            groups[key].append(word) 
                 
        return list(groups.values())  
    
def counter( word: List[str]) -> tuple[int]:
        result = [0]*26 # O(26) = O(1) -> space

        for ch in word:   # O(m) -> time, m is len(word)
            result[ord(ch)-ord('a')] += 1
        
        return tuple(result)