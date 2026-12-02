"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        start = sorted([interval.start for interval in intervals ])
        end = sorted([interval.end for interval in intervals])

        for i in range(1, len(intervals)):
            if start[i] < end[i-1]:
                return False
        
        return True

