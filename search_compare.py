import time
import random

# generates a list of integers from 0 to n-1, shuffled randomly
def make_random_list(n):
    vals = list(range(n))
    random.shuffle(vals)
    return vals

# unchanged
def sequential_search(a_list, item):
    pos = 0
    found = False
    while pos < len(a_list) and not found:
        if a_list[pos] == item:
            found = True
        else:
            pos += 1
    return found

# unchanged
def ordered_sequential_search(a_list, item):
    pos = 0
    found = False
    stop = False
    while pos < len(a_list) and not found and not stop:
        if a_list[pos] == item:
            found = True
        else:
            if a_list[pos] > item:
                stop = True
            else:
                pos += 1
    return found

# unchanged
def binary_search_iterative(a_list, item):
    first = 0
    last = len(a_list) - 1
    found = False
    while first <= last and not found:
        midpoint = (first + last) // 2
        if a_list[midpoint] == item:
            found = True
        else:
            if item < a_list[midpoint]:
                last = midpoint - 1
            else:
                first = midpoint + 1
    return found

# unchanged
def binary_search_recursive(a_list, item):
    if len(a_list) == 0:
        return False
    else:
        midpoint = len(a_list) // 2
        if a_list[midpoint] == item:
            return True
        else:
            if item < a_list[midpoint]:
                return binary_search_recursive(a_list[:midpoint], item)
            else:
                return binary_search_recursive(a_list[midpoint + 1:], item)

# measures average run time of a search function over several iterations
def average_time(func_ref, length, repeats=100):
    timing = 0
    count = 0

    for _ in range(repeats):
        temp_list = make_random_list(length)
        test_item = 99999999

        # some algorithms need sorted data
        if func_ref.__name__ in ["ordered_sequential_search", "binary_search_iterative", "binary_search_recursive"]:
            temp_list.sort()

        begin = time.time()
        result = func_ref(temp_list, test_item)
        end = time.time()

        timing += (end - begin)
        count += 1

    return timing / count if count else 0.0


def run_all():
    lengths = [500, 1000, 5000]
    functions = [
        ("Sequential Search", sequential_search),
        ("Ordered Sequential Search", ordered_sequential_search),
        ("Binary Search Iterative", binary_search_iterative),
        ("Binary Search Recursive", binary_search_recursive)
    ]

    for n in lengths:
        print("\nTesting on list size:", n)
        for label, fn in functions:
            avg_time = average_time(fn, n)
            print(f"{label} took {avg_time:10.7f} seconds to run, on average")


if __name__ == "__main__":
    run_all()
