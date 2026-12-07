class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        count = {}

        for char in text:
            count[char] = count.get(char,0) + 1 
        
        b = count.get('b', 0)
        a = count.get('a', 0)
        l = count.get('l', 0) // 2 
        o = count.get('o', 0) // 2 
        n = count.get('n', 0)

        return min(b,a,l,o,n)