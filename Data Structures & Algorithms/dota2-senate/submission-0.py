class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r_queue, d_queue = deque(), deque()

        for i, s in enumerate(senate):
            if s == "R":
                r_queue.append(i)
            else:
                d_queue.append(i)

        n = len(senate)
        while r_queue and d_queue:
            if r_queue[0] < d_queue[0]:
                d_queue.popleft()
                r_queue.append(r_queue.popleft() + n)
            else:
                r_queue.popleft()
                d_queue.append(d_queue.popleft() + n)
        
        if r_queue:
            return "Radiant"
        else:
            return "Dire"
            