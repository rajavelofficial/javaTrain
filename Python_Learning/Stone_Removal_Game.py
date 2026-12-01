'''class Solution(object):
    def canAliceWin(self, n):
        stones = 10
        alice_turn = True

        while n >= stones:
            n -= stones
            stones -= 1
            alice_turn = not alice_turn

        return not alice_turn'''

"""name = "cryptoraja"

upper = lambda x: x.upper()

print(upper(name))"""

a = [1, 2, 3, 4]
double = map(lambda x : x * 2, a)
print("Double the values :")
print(list(double))

from functools import reduce
b = [1, 2, 3, 4]
mul = reduce(lambda x, y : x * y, b)
print(mul)