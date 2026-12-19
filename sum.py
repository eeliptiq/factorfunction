import helpers

partial_sum_limit = 100000
primes = helpers.pritchard(partial_sum_limit)

sum = 0

for n in range(1, partial_sum_limit):
    addend_sign = helpers.pcount(n, primes)
    if addend_sign == 1:
        sum += n
        print(sum)
    if addend_sign == -1:
        sum -= n
        print(sum)
