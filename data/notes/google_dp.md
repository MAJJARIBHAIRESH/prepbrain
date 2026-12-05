company: Google
year: 2026
topic: dynamic programming
difficulty: medium
source: google_dp_notes.pdf
---
## Coin change problem
Find the minimum number of coins needed to make an amount using bottom-up dynamic programming. Build a 1D array dp of size amount + 1 initialized to infinity, with dp[0] = 0. Time O(amount * coins), space O(amount).
(page 4)

## Longest increasing subsequence
Track the length of the longest strictly increasing subsequence ending at each index in O(n^2) time, or maintain a tails array with binary search to solve it in O(n log n) time.
(page 7)

## Knapsack 0-1 pattern
Each item can either be included or excluded. Iterate capacity backwards in a 1D dp array to avoid reusing the same item twice. Time O(n * W), space O(W).
(page 11)
