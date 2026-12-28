class Solution:
    def isValid(self, s: str) -> bool:
        lookup={
            '(':')',
            '{':'}',
            '[':']'
        }
        st=[]
        for ch in s:
            if ch in lookup:
                st.append(lookup[ch])
            elif not st or st.pop() != ch:
                return False
        return not st