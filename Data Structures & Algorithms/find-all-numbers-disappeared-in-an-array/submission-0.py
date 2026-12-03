class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        missing = []

        for num in range(1, len(nums)+1):
            found = False
            for x in nums: 
                if x == num:
                    found = True
                    break
            if not found: 
                missing.append(num)
        return missing