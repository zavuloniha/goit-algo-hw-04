import timeit
import random

from insertion_sort import insertion_sort
from merge_sort import merge_sort


if __name__== '__main__':
    data_small = [random.randint(0, 1_000) for _ in range(1_000)]
    data_medium = [random.randint(0, 10_000) for _ in range(10_000)]
    data_large = [random.randint(0, 100_000) for _ in range(100_000)]
    data_too_large = [random.randint(0, 1_000_000) for _ in range(1_000_000)]

    time_small_insertion = timeit.timeit(lambda: insertion_sort(data_small[:]), number=10)
    time_small_merge = timeit.timeit(lambda: merge_sort(data_small[:]), number=10)
    time_small_timsort = timeit.timeit(lambda: sorted(data_small[:]), number=10)
    time_small_timsort_s = timeit.timeit(lambda: data_small[:].sort(), number=10)
    time_medium_insertion = timeit.timeit(lambda: insertion_sort(data_medium[:]), number=10)
    time_medium_merge = timeit.timeit(lambda: merge_sort(data_medium[:]), number=10)
    time_medium_timsort = timeit.timeit(lambda: sorted(data_medium[:]), number=10)
    time_medium_timsort_s = timeit.timeit(lambda: data_medium[:].sort(), number=10)
    time_large_insertion = timeit.timeit(lambda: insertion_sort(data_large[:]), number=3)
    time_large_merge = timeit.timeit(lambda: merge_sort(data_large[:]), number=3)
    time_large_timsort = timeit.timeit(lambda: sorted(data_large[:]), number=3)
    time_large_timsort_s = timeit.timeit(lambda: data_large[:].sort(), number=3)
    #time_too_large_insertion = timeit.timeit(lambda: insertion_sort(data_too_large[:]), number=1)
    time_too_large_merge = timeit.timeit(lambda: merge_sort(data_too_large[:]), number=1)
    time_too_large_timsort = timeit.timeit(lambda: sorted(data_too_large[:]), number=1)
    time_too_large_timsort_s = timeit.timeit(lambda: data_too_large[:].sort(), number=1)

    print(f"{'Algorithm': <20} | {'Time small data': <20} | {'Time medium data': <20} | {'Time large data': <20} | {'Time too large data': <20}")
    print(f":{'-'*19} | :{'-'*19} | :{'-'*19} | :{'-'*19} | :{'-'*19}")
    print(f"{'| Insersion sort': <20} | {time_small_insertion: <20.5f} | {time_medium_insertion: <20.5f} | {time_large_insertion: <20.5f} ")
    print(f"{'| Merge sort': <20} | {time_small_insertion: <20.5f} | {time_medium_merge: <20.5f} | {time_large_merge: <20.5f} | {time_too_large_merge: <20.5f}")
    print(f"{'| Timsort sorted': <20} | {time_small_timsort: <20.5f} | {time_medium_timsort: <20.5f} | {time_large_timsort: <20.5f} | {time_too_large_timsort: <20.5f}")
    print(f"{'| Timsort sort': <20} | {time_small_timsort_s: <20.5f} | {time_medium_timsort_s: <20.5f} | {time_large_timsort_s: <20.5f} | {time_too_large_timsort_s: <20.5f}")


