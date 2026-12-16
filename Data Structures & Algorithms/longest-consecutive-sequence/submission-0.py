class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        aux=0;
        conjunto = set(nums)
        for n in conjunto:
            if (n-1) not in conjunto:
                largo=1
                while (n+largo) in conjunto:
                    largo +=1
                aux = max(aux,largo)
        return aux
