import sys
import typing

def fibonacci(rank):
    rank = int(rank)
    a, b = 0, 1
    if rank == 0:
        return a
    elif rank == 1:
        return b
    else:
        for _ in range(rank-1):
            c = b + a
            a = b 
            b = c

        return b
