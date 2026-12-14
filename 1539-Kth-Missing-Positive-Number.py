class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        missing = 0
        x = 0

        for i in range(len(arr)):
            x += 1
            while arr[i] != x:
                missing += 1
                if missing == k:
                    return x
                x += 1
            
        while missing < k:
            x += 1
            missing += 1

        return x
