class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        window = 0
        for i in nums:
            if i == 1:
                window +=1
        
        l = 0
        r = 0
        one = 0

        while r < window:
            if nums[r] == 1:
                one +=1
            r +=1
        res = window - one
        while r < len(nums)*2 and l < r :
            if nums[l % len(nums)] == 1:
                one -=1
            if nums[r % len(nums)] == 1:
                one +=1
            res = min(res, window -one)
            l +=1
            r +=1
        return res



