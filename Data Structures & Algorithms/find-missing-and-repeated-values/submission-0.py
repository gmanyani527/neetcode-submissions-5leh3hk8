class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        count = {} 
        n = len(grid)
        total = n * n 

        for row in grid:
            for num in row: 
                count[num] = count.get(num,0) + 1 
        repeated = 0
        missing = 0

        for num in range(1, total + 1):
            if num not in count: 
                missing = num
            elif count[num] == 2: 
                repeated = num
        return [repeated, missing]