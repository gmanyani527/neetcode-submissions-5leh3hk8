class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        missing = [] 

        for i in range(1, len(nums) + 1):
            found = False
            for x in nums: 
                if i == x: 
                    found = True
                    break 
            if not found: 
                missing.append(i)
        return missing