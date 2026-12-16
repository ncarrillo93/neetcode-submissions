class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        s = re.sub(r"[^a-z0-9]", "", s)

        largo=len(s)
        result=0
        x=0
        for n in s:
            if n!= s[largo-1-x]:
                result+=1
            x+=1
        return not bool(result)