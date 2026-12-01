class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dic = {}

        for i in nums:
            if i in dic:
                dic[i] +=1
            else:
                dic[i] =1
        
        sorted_arr = [[] for _ in range(len(nums))]

        for i,j in dic.items():
            sorted_arr[j-1].append(i)
        res = []
        for i in range(len(nums),0,-1):
            for s in sorted_arr[i-1]:
                res.append(s)
                if len(res) == k:
                    return res
        return False
