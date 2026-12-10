class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        def clean(s):
            A = []
            for c in s:
                if c == "#":
                    if A:
                        A.pop()
                else:
                    A.append(c)
            return A
        rs1 = clean(s)
        rs2 = clean(t)
        if ''.join(rs1) == ''.join(rs2):
            return True
        return False

        
