import random, time, sys
import tabulate
sys.setrecursionlimit(1000000)

def ssort(L):
    for i in range(len(L)):
        #print(L)
        m = L.index(min(L[i:]))
        L[i], L[m] = L[m], L[i]
    return L


def qsort(a, pivot_fn):
    if len(a) <= 1:
        return a
    pivot = pivot_fn(a)
    left = [x for x in a if x < pivot]
    middle = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return qsort(left, pivot_fn) + middle + qsort(right, pivot_fn)
    
def time_search(sort_fn, mylist):
    """
    Return the number of milliseconds to run this
    sort function on this list.

    Note 1: `sort_fn` parameter is a function.
    Note 2: time.time() returns the current time in seconds. 
    You'll have to multiple by 1000 to get milliseconds.

    Params:
      sort_fn.....the search function
      mylist......the list to search
      key.........the search key 

    Returns:
      the number of milliseconds it takes to run this
      search function on this input.
    """
    start = time.time()
    sort_fn(mylist)
    return (time.time() - start) * 1000
    ###

def compare_sort(sizes=[100, 200, 500, 1000, 2000, 3000, 4000, 5000, 7500, 10000], shuffle=True):
    """
    Compare the running time of different sorting algorithms.

    Returns:
      A list of tuples of the form
      (n, linear_search_time, binary_search_time)
      indicating the number of milliseconds it takes
      for each method to run on each value of n
    """
   # qsort with the two pivot-choice strategies
    qsort_fixed_pivot = lambda L: qsort(L, lambda a: a[0])
    qsort_random_pivot = lambda L: qsort(L, lambda a: random.choice(a))
    tim_sort = sorted
    result = []
    for size in sizes:
        # create the list in ascending order
        mylist = list(range(size))
        # shuffles the list if needed
        if shuffle:
            random.shuffle(mylist)
        # pass each algorithm its own copy: ssort sorts in place, which would otherwise hand already-sorted input to later algorithms
        result.append([
            len(mylist),
            time_search(qsort_fixed_pivot, list(mylist)),
            time_search(qsort_random_pivot, list(mylist)),
            time_search(ssort, list(mylist)),
            time_search(tim_sort, list(mylist)),
        ])
    return result
    ###

def print_results(results):
    """ change as needed for comparisons """
    print(tabulate.tabulate(results,
                            headers=['n', 'qsort-fixed-pivot', 'qsort-random-pivot', 'ssort', 'timsort'],
                            floatfmt=".3f",
                            tablefmt="github"))

def test_print():
    print("Random permutations:")
    print_results(compare_sort(shuffle=True))
    print("\nAlready-sorted lists:")
    print_results(compare_sort(shuffle=False))

random.seed()
test_print()
