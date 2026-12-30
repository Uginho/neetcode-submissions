class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we are recieving a list, an int, and returning a list of ints
        # we want to keep count of the frequency of every num in nums
        # we need to check the frequncy of each num. then return the top k val appearing most frequently
        # we can create a hash. w key=num. & val=amount of times seen.
        count = {}
        frequency = [[]for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            frequency[c].append(n)

        result = []
        for i in range(len(frequency) - 1, 0, -1):
            for n in frequency[i]:
                result.append(n)
                if len(result) == k:
                    return result


            '''if num not in group:
                group[num] = []
            group[num].append(key)
            if count.group == k:
                '''
        