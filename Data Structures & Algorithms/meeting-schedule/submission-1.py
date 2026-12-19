"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # first sort based on lambda x: x[0] (start time)

        sortedIntervals = sorted(intervals, key=lambda x: x.start)
        
        i = 0
        while i < len(sortedIntervals)-1:
            if sortedIntervals[i].end > sortedIntervals[i+1].start:
                return False
            i+=1
        return True
