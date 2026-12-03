import sys
import typing

def fibonacci(rank):
    rank = int(rank)
    a, b = 0, 1
    for i in range(rank-2):
        c = b + a
        a = b 
        b = c

    return b
