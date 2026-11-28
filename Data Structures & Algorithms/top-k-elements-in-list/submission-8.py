class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        frequencies = defaultdict(list)
        most_frequent = list()
        for num, count in counts.items():
            frequencies[count].append(num)
        while len(most_frequent) < k:
            most_frequent += frequencies.pop(max(frequencies))
        return most_frequent
