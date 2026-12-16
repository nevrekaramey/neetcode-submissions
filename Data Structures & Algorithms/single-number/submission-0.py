class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        num_count = {}
        

        for n in nums:
            if n in num_count:
                num_count[n] +=1
            else:
                num_count[n] = 1

        res = [key for key, value in num_count.items() if value == 1]

        return res[0]
        