from helpers import *

def omega(n, prime_set):
    # Finds the multiplicity for every prime factor of n
    # The factors themselves are not important here
    factor_category = []
    for p in prime_set:
        multiplicity = 0
        while n % p == 0:
            n //= p
            multiplicity += 1
        if multiplicity > 0:
            factor_category.append(multiplicity)
        if n == 1:
            break
    return sorted(factor_category)

limit = 2**20
primes = pritchard(limit)

factor_cats = []
li = 0
for n in range(1, limit):
    fc = omega(n, primes)
    if fc not in factor_cats:
        factor_cats.append(fc)
        if len(fc) == 1:
            types = len(factor_cats)
            print(str(types - li) + " new types of omega values up to 2^" + str(fc[0]) + ", total = " + str(types))
            li = types
