class Solution(object):
    def prefixesDivBy5(self, nums):
        """
        :type nums: List[int]
        :rtype: List[bool]
        """
        answer = []
        rem = 0
        for bit in nums:
            rem = (rem * 2 + bit) % 5
            answer.append(rem == 0)
        return answer