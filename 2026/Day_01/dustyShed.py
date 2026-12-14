from pathlib import Path
import heapq
from collections import Counter
import math


def dusty_shed_helper(data):
    ''' 
    Parse data from CSV file 
    '''

    with open(data, mode='r', encoding='utf-8') as file:

        numbers = [int(line.strip()) for line in file if line.strip()]  
    return compute_frequency(numbers)


def compute_frequency(numbers):
    ''' 
    Find the count of each item
    '''

    freq = {} 

    for item in numbers:
        if item not in freq: 
            freq[item] = 1
        else:
            freq[item] += 1
    return three_largest(freq)


def three_largest(numberCount):
    '''
    Returns the multiple of the three largest numbers (by frequency) using a max heap.
    When using a maxheap, the largest items are at the root of the heap
    '''

    newNumCount = Counter(numberCount)

    # create a list of tuples containing the key, val pairs from dictionary 
    max_heap = [(-freq, key) for key, freq in newNumCount.items()]

    # build the max heap 
    heapq.heapify(max_heap)

    multiples = []

    k = 3

    # pop the largest 3 items from the max-heap, returning their multiple
    while k > 0:
        val = heapq.heappop(max_heap)
        multiples.append(val)
        k -= 1 
    return math.prod(val for _, val in multiples)



file_path = Path(__file__).parent / "data.csv"
test_data = dusty_shed_helper(file_path)
print(test_data)

# ans= 82169685