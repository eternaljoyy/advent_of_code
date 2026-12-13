from pathlib import Path
import heapq

def dusty_shed_helper(data):
    ''' 
    Parse data from CSV file 
    '''

    with open(data, mode='r', encoding='utf-8') as file:

        numbers = [int(line.strip()) for line in file if line.strip()]  
    return numbers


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
    return freq 


def three_largest(numberCount):
    '''
    Returns the multiple of the three largest numbers (by frequency) using a max heap.
    When using a maxheap, the largest items are at the root of the heap
    '''  
    return 








file_path = Path(__file__).parent / "data.csv"
test_data = dusty_shed_helper(file_path)
print(test_data)