class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s)
        maxHeap = [ [-cnt, char] for char, cnt in count.items()]
        heapq.heapify(maxHeap)

        res = ""
        prev = None

        while maxHeap or prev:
            if prev and not maxHeap:
                return ""

            cnt, char = heapq.heappop(maxHeap)
            res +=char
            cnt +=1

            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None
            
            if cnt:
                prev = [cnt, char]

        return res