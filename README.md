# Set Cover Blitz

[![make.fun bounty](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) [![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/fguo7370/set-cover-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) [![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/fguo7370/set-cover-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

An exact minimum set cover solver. Given a universe of elements and a collection of subsets, it finds the smallest number of subsets whose union covers the whole universe — or reports `-1` when no cover exists. The solver in `main.py` uses branch-and-bound search with reductions and lower bounds, so the answer it returns is provably optimal, not a greedy approximation.

## Running

Requires Python 3 (standard library only, no dependencies):

```bash
python3 main.py < input.txt
```

### Input format

Whitespace-separated integers:

- `T` — number of test cases
- For each case: `u m` — universe size (`u` elements, numbered `0` to `u-1`) and number of sets (`m`)
- Then `m` sets, each given as `k` followed by the `k` elements it contains

### Example

Input:

```text
1
3 3
2 0 1
2 1 2
2 0 2
```

Output:

```text
2
```

One line is printed per test case: the size of a minimum set cover, or `-1` if the universe cannot be covered.

If a single `.in` file is present in `/input`, the solver reads it instead of standard input and writes the result to the corresponding `.out` file in `/output`.

## License

MIT — see [LICENSE](LICENSE).
