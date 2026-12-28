requirements: seaborn, numpy

the function in question: for a positive integer n:
f(1) = 0,
f(n) = 0 if n is divisible by any perfect square other than 1,
f(n) = 1 if n has an odd number of distinct prime factors,
f(n) = -1 if n has an even number of distinct prime factors

by analytic continuation*:

∞

Σ nf(n) = 13

1

*specifically...

ζ(-1) - 1 = 2 + 3 + 4 + 5 + 6 + 7... = -13/12

Q = (1-2)(1-3)(1-5)(1-7)(1-11)(1-13)(1-17)... = 1/ζ(-1) = -12

Q*(ζ(-1) - 1) = 13 and gives the summation stated above

open problems:

considering all partial sums, is there a maximum absolute value, or do the absolute values grow arbitrarily large?

considering all partial sums, are there infinitely many positive AND negative partial sums?
