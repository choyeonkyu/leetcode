class Solution(object):
    def minMeetingRooms(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        s = sorted(i[0] for i in intervals)
        e = sorted(i[1] for i in intervals)
        rooms, j = 0, 0
        for i in s:
            if i >= e[j]:
                j += 1
            else:
                rooms += 1
        return rooms