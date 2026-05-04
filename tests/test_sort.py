import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from strategies.bubble_sort import BubbleSort
from strategies.merge_sort import MergeSort
from strategies.insertion_sort import InsertionSort


# ── Bubble Sort ───────────────────────────────────────────────

def test_bubble_sort_basic():
    result = BubbleSort().sort([5, 3, 1, 4, 2])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_bubble_sort_already_sorted():
    result = BubbleSort().sort([1, 2, 3, 4, 5])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_bubble_sort_reverse():
    result = BubbleSort().sort([5, 4, 3, 2, 1])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_bubble_sort_single_element():
    result = BubbleSort().sort([42])
    assert result.sorted_list == [42]

def test_bubble_sort_empty():
    result = BubbleSort().sort([])
    assert result.sorted_list == []

def test_bubble_sort_duplicates():
    result = BubbleSort().sort([3, 1, 2, 1, 3])
    assert result.sorted_list == [1, 1, 2, 3, 3]

def test_bubble_sort_metrics():
    result = BubbleSort().sort([3, 1, 2])
    assert result.comparisons > 0
    assert result.execution_time >= 0


# ── Merge Sort ────────────────────────────────────────────────

def test_merge_sort_basic():
    result = MergeSort().sort([5, 3, 1, 4, 2])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_merge_sort_already_sorted():
    result = MergeSort().sort([1, 2, 3, 4, 5])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_merge_sort_reverse():
    result = MergeSort().sort([5, 4, 3, 2, 1])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_merge_sort_single_element():
    result = MergeSort().sort([7])
    assert result.sorted_list == [7]

def test_merge_sort_empty():
    result = MergeSort().sort([])
    assert result.sorted_list == []

def test_merge_sort_duplicates():
    result = MergeSort().sort([4, 2, 4, 1, 2])
    assert result.sorted_list == [1, 2, 2, 4, 4]

def test_merge_sort_metrics():
    result = MergeSort().sort([3, 1, 2])
    assert result.comparisons > 0
    assert result.execution_time >= 0


# ── Insertion Sort ────────────────────────────────────────────

def test_insertion_sort_basic():
    result = InsertionSort().sort([5, 3, 1, 4, 2])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_insertion_sort_already_sorted():
    result = InsertionSort().sort([1, 2, 3, 4, 5])
    assert result.sorted_list == [1, 2, 3, 4, 5]
    assert result.swaps == 0   # nenhuma troca necessária

def test_insertion_sort_reverse():
    result = InsertionSort().sort([5, 4, 3, 2, 1])
    assert result.sorted_list == [1, 2, 3, 4, 5]

def test_insertion_sort_single_element():
    result = InsertionSort().sort([99])
    assert result.sorted_list == [99]

def test_insertion_sort_empty():
    result = InsertionSort().sort([])
    assert result.sorted_list == []

def test_insertion_sort_duplicates():
    result = InsertionSort().sort([2, 2, 1, 1])
    assert result.sorted_list == [1, 1, 2, 2]

def test_insertion_sort_metrics():
    result = InsertionSort().sort([3, 1, 2])
    assert result.comparisons > 0
    assert result.execution_time >= 0


# ── Consistência entre algoritmos ────────────────────────────

def test_all_algorithms_produce_same_result():
    data = [9, 3, 7, 1, 5, 8, 2, 6, 4]
    r1 = BubbleSort().sort(data)
    r2 = MergeSort().sort(data)
    r3 = InsertionSort().sort(data)
    assert r1.sorted_list == r2.sorted_list == r3.sorted_list

def test_original_list_is_not_mutated():
    data = [3, 1, 2]
    original = data[:]
    BubbleSort().sort(data)
    assert data == original
