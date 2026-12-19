from numpy import ndarray
from math import isqrt

def pritchard(limit):
    """ Pritchard sieve of primes up to limit """
    members = ndarray(limit + 1, dtype=bool)
    if members is not None:
        print("ARRAY CREATED")
    members.fill(False)
    members[1] = True
    steplength, prime, rtlim, nlimit = 1, 2, isqrt(limit), 2
    primes = []
    while prime <= rtlim:
        if steplength < limit:
            for w in range(1, len(members)):
                if members[w]:
                    n = w + steplength
                    while n <= nlimit:
                        members[n] = True
                        n += steplength
            steplength = nlimit

        np = 5
        mcpy = members.copy()
        for w in range(1, len(members)):
            if mcpy[w]:
                if np == 5 and w > prime:
                    np = w
                n = prime * w
                if n > nlimit:
                    break  # no use trying to remove items that can't even be there
                members[n] = False  # no checking necessary now

        if np < prime:
            break
        '''else:
            try:
                print("Primes Found Recently: " + str(primes)[-30:])
            except IndexError:
                print("Primes Found Recently: " + str(primes))''' # FOR VERIFYING LARGE COMPUTATIONS
        primes.append(prime)
        prime = 3 if prime == 2 else np
        nlimit = min(steplength * prime, limit)  # advance wheel limit

    newprimes = [i for i in range(2, len(members)) if members[i]]
    return sorted(primes + newprimes)

def pcount(k: int, primes: [int]) -> int:
    if k < 2:
        return 0
    odd = False
    for p in primes:
        if k % p == 0:
            odd = not odd
        if k % (p**2) == 0:
            return 0
    if odd: return 1
    if not odd: return -1
