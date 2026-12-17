class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        jumps = [(nums[i+1]-nums[i], nums[i+2]-nums[i]) for i in range(len(nums) - 2)]
        jumps.append((nums[len(nums)-1] - nums[len(nums)-2], None))

        longest = 0

        for i in range(len(jumps)):
            skip = True
            offset = jumps[i][0]
            j = i+1
            while j < len(jumps) and (offset == jumps[j][0] or (skip and (offset * 2) == jumps[j][1])):
                if offset != jumps[j][0]:
                    skip = False
                    j += 1

                j += 1

            if skip and (j < len(jumps) or i > 0):
                j += 1
                
            longest = max(longest, j - i + 1)

            if jumps[i][1] != None:
                offset = jumps[i][1] / 2
                j = i+2
                while j < len(jumps) and offset == jumps[j][0]:
                    j += 1
                    
                longest = max(longest, j - i + 1)

            if longest > len(jumps) - i:
                break

        return longest
