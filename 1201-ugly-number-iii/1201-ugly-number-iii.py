class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """ 
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        def lcm(a, b):
            return (a * b) // gcd(a, b)

        def judge(k):
            n = 0
            for i in (a, b, c):
                n += k//i
            # a,b | b,c | c,a
            for x, y in [(a,b), (b,c), (c,a)]:
                n -= k//lcm(x,y)
            # a,b,c
            n += k//lcm(lcm(a,b),c)
            return n
        
        start, end = min(a,b,c), n*min(a,b,c)
        while end - start > 1:
            mid = (start + end)//2
            temp = judge(mid)
            if temp < n:
                start = mid
            else:
                end = mid
        return end