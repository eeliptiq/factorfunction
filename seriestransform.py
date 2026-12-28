import math

def transform_series(series, product):
    '''This is based on the method that multiplies the zeta function,
    in sum form, by an infinite product based on prime numbers, which sieves out
    every term except 1. This is a generalized form of that technique, which can only
    calculate a finite set of terms, rather than prove a particular pattern that arises
    in the output sum. The expectation is to work with integers, and if used correctly,
    the result should apply if every integer term in BOTH series is raised to the SAME exponent.'''

    '''The input called "series" should consist of a weight for every index, e.g. to represent
    the series 2 + 3 + 5 + 7 + 11, you would input [0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1].

    You can also use positive and negative integers as weights, random e.g. the series
    1 + (-1)*2 + 2*3 + (-2)*4 + 3*5 + (-3)*6 looks like [1, -1, 2, -2, 3, -3]

    The input called "product" works differently. Instead of listing a weight for each index+1,
    you just list the integers themselves, and each term in the product is (1-n), e.g. you would write
    (1-2)(1-3)(1-5)(1-7) as [2, 3, 5, 7]. Integers can be repeated, or go out of order, if you want.
    Negative integers are allowed, and technically zero is allowed, but multiplying by (1-0) is pointless.'''

    sum_length = len(series)
    # prod_length = len(product)

    product.sort()
    # prod_max = product[-1]

    for prod_term in product:
        magnitude = abs(prod_term) # Positive and negative product terms act on the same index in the sum
        extent = sum_length // magnitude  # No point in calculating unreached values
        new_series = series.copy() # Important to change all sum terms at the same time
        for i in range(0, extent + 1): # +1 may not be necessary but just in case
            term_target = i*magnitude  # Using the product to find which term of the sum is affected
            if term_target != 0: # Keeping zero indexing for legibility, even though 0 doesn't matter
                if term_target < sum_length:  # Sanity check for edge case
                    new_series[term_target] -= series[i] # Finally
        series = new_series.copy()

    return series

def summarize_result(series):
    weights = {}
    for i in range (1, len(series)):
        if series[i] in weights:
            weights[series[i]].append(i)
        else:
            weights[series[i]] = [i]
    return weights


'''Tests

start_series = [0,1,1,1,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0]
prime_set = [2,3,5,7,11,13,17,19,23,29,31]

new_series = transform_series(start_series, prime_set)
summary = summarize_result(new_series)
print(new_series)
print(summary)'''



