class Solution:
    def isValid(self, s: str) -> bool:
        # {([])}
        d={
            ']':'[',
            '}':'{',
            ')':'('
        }
        st = []
        for br in s:
            if br in d:
                if not st:
                    return False
                else:
                    if d[br] == st[-1]:
                        st.pop()
                    else:
                        return False
            else:
                st.append(br)
        return not st
