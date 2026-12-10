class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos=defaultdict(int)
        for idx, num in enumerate(nums):
            pos[num]=idx
        for op in operations:
            nums[pos[op[0]]]=op[1]
            pos[op[1]]=pos[op[0]]
            del pos[op[0]]
        return nums