# CMPS 6610 Problem Set 6
## Answers

**Name:** Marcus Rojo


Place all written answers from this assignment here for easier grading.




- **1a. (7 pts)**
Let X be the number of comparisons, with E[X] ≤ 2n ln n. By using Markov, for any constant c > 0: P[X ≥ cn²] ≤ 2n ln n / (cn²) = O(log n / n). This means the probability of Ω(n²) comparisons goes to 0 as n grows.




- **1b. (8 pts)**
With E[X] ≤ cn ln n, Markov gives P[X ≥ 10cn ln n] ≤ cn ln n / (10cn ln n) = 1/10. This means that Quicksort exceeds 10× its expected work at most 10% of the time. This is only a constant bound that doesn't improve with n. Markov uses just the mean, and as a result, it can't show strong concentration. Stronger tail bounds (e.g., Chernoff) also show Quicksort's work is in fact O(n log n) with high probability.

ALSO: if instead E[X] = 2n ln n and c is arbitrary, the bound is then 2/(10c) = 1/(5c).


- **2a. (10 pts)**
First, run A up to k = ⌈ln(1 − δ) / ln(1 − ε)⌉ times, and check each output with C. Then, return the first output that checks as correct, or otherwise return the last one. With such, the runs are independent, so all k fail
with probability (1 − ε)^k ≤ 1 − δ. As a result, A′ succeeds with probability ≥ δ.

Work: each round costs O(W(n)), so the total is O(W(n) · ln(1 − δ) / ln(1 − ε)) = O((W(n)/ε) · ln(1/(1 − δ))).

NOTE: In this question, W(n) bounds the work of one run of A plus its check. If A's work is T(n), then I'd replace W(n) with T(n) + W(n). 


- **2b. (10 pts)**
First, repeat A(I) until C confirms the output is correct, then return it. The output is always correct because it has been verified. Then, each run succeeds independently with probability ε, so the number of runs is geometric with mean 1/ε. Each run plus its check costs O(W(n)).

The expected work: O(W(n)/ε).

NOTE: Here, W(n) bounds one run of A plus its check. If A's own work is T(n), the expected work is O((T(n) + W(n))/ε).



- **3b. (5 pts)**
  Times in ms:

  | n | fixed pivot (random input) | random pivot (random input) | ssort (random input) | fixed pivot (sorted input) | random pivot (sorted input) | ssort (sorted input) |
  |--:|--:|--:|--:|--:|--:|--:|
  | 100 | 0.075 | 0.072 | 0.093 | 0.377 | 0.098 | 0.074 |
  | 200 | 0.147 | 0.161 | 0.347 | 1.019 | 0.150 | 0.268 |
  | 500 | 0.442 | 0.454 | 2.465 | 6.448 | 0.436 | 1.668 |
  | 1000 | 0.869 | 0.995 | 8.606 | 26.708 | 0.919 | 6.624 |
  | 2000 | 1.861 | 2.140 | 33.716 | 105.922 | 2.103 | 26.594 |
  | 3000 | 2.912 | 3.459 | 74.317 | 239.216 | 3.054 | 59.720 |
  | 4000 | 4.008 | 4.531 | 131.309 | 467.742 | 5.733 | 110.777 |
  | 5000 | 5.712 | 5.915 | 209.587 | 701.789 | 5.485 | 165.695 |
  | 7500 | 9.240 | 8.997 | 462.034 | 1622.448 | 8.664 | 463.890 |
  | 10000 | 11.231 | 12.652 | 822.718 | 2827.173 | 12.455 | 691.153 |

Asymptotics: On random input, both Quicksorts grow about 13× from n = 1,000 to 10,000, matching n log n (predicted ≈ 13.3×). Selection sort grows about 100×, matching Θ(n²).

Input type: On sorted input, the fixed (first-element) pivot is always the minimum. Every split is maximally unbalanced, so the work becomes Θ(n²). It is about 250× slower than on random input and significantly slower than selection sort. The random pivot is unaffected (about 12 ms regardless of the way), since its expected O(n log n) bound holds for every input. Selection sort is Θ(n²) regardless of input order.



- **3c. (5 pts)**
The fastest implementation: random-pivot Quicksort, compared with `sorted` (Timsort). Times in ms at n = 10,000:

  | input | qsort (random pivot) | sorted |
  |--|--:|--:|
  | random | 12.652 | 1.077 |
  | sorted | 12.455 | 0.047 |

On random input, Timsort is about 10× faster. Both are O(n log n), but Timsort is an optimized C code, while my qsort is Python that creates new lists at each level. On sorted input, Timsort is about 250× faster and runs in Θ(n). This is because it detects already-sorted runs, and a sorted list is one single run. Quicksort, as a result, evidently can't take advantage of an existing order.
