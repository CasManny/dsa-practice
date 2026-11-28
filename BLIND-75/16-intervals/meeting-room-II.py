import heapq

class Solution:
    def minMeetingRooms(self, intervals):
        if not intervals:
            return 0

        # Sort meetings by starting time
        intervals.sort()

        min_heap = []

        for start, end in intervals:

            # Is a room available?
            if min_heap and min_heap[0] <= start:
                heapq.heappop(min_heap)

            # Assign the current meeting to a room
            heapq.heappush(min_heap, end)

        return len(min_heap)

sol = Solution()

print(sol.minMeetingRooms([[1,5],[3,6],[2,3]]))