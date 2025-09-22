import random
import time

def get_me_random_list(n):
    """Generate list of n elements in random order"""
    a_list = list(range(n))
    random.shuffle(a_list)
    return a_list


def insertion_sort(a_list):
    for index in range(1, len(a_list)):
        current_value = a_list[index]
        position = index
        while position > 0 and a_list[position - 1] > current_value:
            a_list[position] = a_list[position - 1]
            position -= 1
        a_list[position] = current_value
    return a_list


def shell_sort(a_list):
    sublist_count = len(a_list) // 2
    while sublist_count > 0:
        for start_position in range(sublist_count):
            gap_insertion_sort(a_list, start_position, sublist_count)
        sublist_count //= 2
    return a_list


def gap_insertion_sort(a_list, start, gap):
    for i in range(start + gap, len(a_list), gap):
        current_value = a_list[i]
        position = i
        while position >= gap and a_list[position - gap] > current_value:
            a_list[position] = a_list[position - gap]
            position -= gap
        a_list[position] = current_value


def python_sort(a_list):
    return sorted(a_list)


def benchmark_sort(func, size, runs=100):
    total_time = 0
    for _ in range(runs):
        mylist = get_me_random_list(size)
        start = time.time()
        func(mylist)
        total_time += (time.time() - start)
    return total_time / runs


def main():
    list_sizes = [500, 1000, 5000]
    funcs = [python_sort, insertion_sort, shell_sort]

    for size in list_sizes:
        print(f"\n--- Benchmarking with list size {size} ---")
        for f in funcs:
            avg_time = benchmark_sort(f, size)
            print(f"{f.__name__.replace('_', ' ').title()} took {avg_time:10.7f} seconds to run, on average")


if __name__ == "__main__":
    main()
