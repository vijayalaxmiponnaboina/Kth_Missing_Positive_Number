class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        nums=[]
        num=1
        while len(nums)<k:
            if num not in arr:
                nums.append(num)
            num+=1
        return nums[k-1]

