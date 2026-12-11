class Solution(object):
    def maxDistance(self, arrays):
        smallest=arrays[0][0]
        largest=arrays[0][-1]
        distance=0
        for i in range(1,len(arrays)):
            distance=max(distance,arrays[i][-1]-smallest,largest-arrays[i][0])
            smallest=min(smallest,arrays[i][0])
            largest=max(largest,arrays[i][-1])
        return distance