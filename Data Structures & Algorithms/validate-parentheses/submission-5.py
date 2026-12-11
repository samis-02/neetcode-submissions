class Solution:
    def isValid(self, s: str) -> bool:
        
        d = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        hs = []
        # []
        for char in s:
            if char in d:
                if not hs:
                    return False
                elif d[char] == hs[-1]:
                    hs.pop()
                else:
                    return False
            else:
                hs.append(char)
        
        if not hs :
            return True
        else:
            return False
                    