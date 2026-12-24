class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        index_hash={}
        for i in range(len(nums)):
            if nums[i] in index_hash:
                if abs(i-index_hash[nums[i]])<=k:
                    return True
            index_hash[nums[i]]=i
        return False