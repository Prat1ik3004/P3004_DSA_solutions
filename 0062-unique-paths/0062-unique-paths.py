class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def fact(num):
            if num <= 1:
                return 1
            return num * fact(num - 1)

        unique_way_up= (m + n - 2) 
        unique_way1 = (m - 1)
        unique_way2 = n - 1

        ways = fact(unique_way_up) // (fact(unique_way2) * fact(unique_way1))

        return ways