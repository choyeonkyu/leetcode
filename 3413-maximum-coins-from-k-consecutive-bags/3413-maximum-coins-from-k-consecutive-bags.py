class Solution(object):
    def maximumCoins(self, coins, k):
        """
        :type coins: List[List[int]]
        :type k: int
        :rtype: int
        """
        def slide(segs):
            segs.sort(key=lambda x:x[0])
            pre_sum = [0] * (len(segs)+1)
            for i, (l,r,c) in enumerate(segs):
                pre_sum[i+1] = pre_sum[i] + (r-l+1)*c
            answer = 0
            pointer = 0
            for i, (l,r,c) in enumerate(segs):
                R = l+k-1
                while pointer < len(segs) and segs[pointer][1] <= R:
                    pointer += 1
                cur_sum = pre_sum[pointer]-pre_sum[i]
                if pointer < len(segs) and segs[pointer][0]<=R:
                    cur_sum += (R-segs[pointer][0]+1)*segs[pointer][2]
                # print(cur_sum)
                answer = max(cur_sum, answer)
            return answer
        return max(slide(coins), slide([(-r, -l, c) for (l, r, c) in coins]))