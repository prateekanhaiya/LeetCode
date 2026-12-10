
class Solution(object):
    def arrayChange(self, nums, operations):
        mp = {v: i for i, v in enumerate(nums)}

        for old, new in operations:
            i = mp[old]
            nums[i] = new
            mp[new] = i
            del mp[old]

        return nums
