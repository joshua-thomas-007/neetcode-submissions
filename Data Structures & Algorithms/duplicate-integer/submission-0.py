class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        listlen = len(nums)
        set1 = set(nums)
        if len(set1) < listlen:
            return True
        else:
            return False
        