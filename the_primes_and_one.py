from seriestransform import *
from omega_function import omega

# This file is designed to analyze the sum of the prime numbers + 1, i.e.
# 1 + 2 + 3 + 5 + 7 + 11 + 13 + 17 + 19...
# Similarly to the other series we analyzed, we multiply it by (1-2)(1-3)(1-5)(1-7)(1-11)...
# To find the values in the new sum, and look for a piecewise function that represents them

def eratosthanes_plus_one(limit):
    # Sieve of Eratosthanes specifically to format the list for this file
    # If you don't need this format, then the Pritchard sieve in helpers.py is more efficient
    sum_output = [1] * limit
    product_output = []
    for i in range(2, len(sum_output)):
        if sum_output[i] == 1:
            product_output.append(i)
            for j in range(2*i, len(sum_output), i):
                sum_output[j] = 0

    return sum_output, product_output

sm, prod = eratosthanes_plus_one(100000)
new_sum = transform_series(sm, prod)
new_summary = summarize_result(new_sum)

for key, value in new_summary.items():
    factor_cats = []
    for v in value:
        fact_cat = omega(v, prod)
        if fact_cat not in factor_cats:
            factor_cats.append(fact_cat)
    print("Factor categories for integers with weight " + str(key) + ":")
    print(factor_cats)

'''
Tentative (experimental) Results:

1. Any integer that is NOT cube-free has weight 0
2. Any integer that is divisible by the square of a composite number has weight 0
3. Any prime number has weight 1
4. For square-free integers, using the number of distinct prime factors ω(n), weight = (ω(n) - 1)*(-1)^(ω(n) - 1)
    i.e. if ω(n) = 2, weight = -1, if ω(n) = 3, weight = 2, if ω(n) = 4, weight = -3, if ω(n) = 5, weight = 4, etc.
    (Technically this rule implies Rule 3, but it's easier to state Rule 3 directly.)
5. For integers that are cube-free but not square-free, with only one prime^2 divisor, weight = (-1)^ω(n)
    i.e. if ω(n) = 2, weight = 1, if ω(n) = 3, weight = -1, if ω(n) = 4, weight = 1, if ω(n) = 5, weight = -1, etc.
    This rule can also be calculated with Ω(n), because for such integers Ω(n) always = ω(n) + 1 
'''


