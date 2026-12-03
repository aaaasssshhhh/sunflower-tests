import sys
import typing

def fib_helper(n):
    if n <= 1:
        return n
    return fib_helper(n-1) + fib_helper(n-2)

def fibonacci(rank):
    rank = int(rank)

    if not rank >= 0:
        raise ValueError("fibonacci only works for positive values up to 5")

    return fib_helper(rank) 
