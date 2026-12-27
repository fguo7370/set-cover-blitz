"""Minimum cardinality set cover on a small bitmask universe."""
import sys
from pathlib import Path


def minimum_cover(u, sets):
    remaining = (1 << u) - 1
    forced = 0
    while remaining:
        # Larger sets come first, so all possible dominators are already kept.
        maximal = []
        for s in sorted({s & remaining for s in sets} - {0},
                        key=int.bit_count, reverse=True):
            if not any(s & t == s for t in maximal):
                maximal.append(s)
        sets = maximal
        once = twice = 0
        for s in sets:
            twice |= once & s
            once |= s
        if once != remaining:
            return -1
        unique = once ^ twice
        if not unique:
            break
        for s in sets:
            if s & unique:
                forced += 1
                remaining &= ~s
    else:
        return forced

    # Reindex elements by increasing number of choices. A chosen set has
    # no remaining elements, so the first remaining bit always gives MRV.
    elements = sorted((1 << i for i in range(u) if remaining >> i & 1),
                      key=lambda b: sum(bool(s & b) for s in sets))
    sets = [sum(1 << i for i, b in enumerate(elements) if s & b)
            for s in sets]
    full = (1 << len(elements)) - 1
    choices = {}
    compatible = {}
    for i in range(len(elements)):
        b = 1 << i
        choices[b] = [s for s in sets if s & b]
        together = 0
        for s in choices[b]:
            together |= s
        compatible[b] = ~together

    best = 0
    left = full
    while left:
        left &= ~max(sets, key=lambda s: (s & left).bit_count())
        best += 1

    seen = {}
    largest = sets[0].bit_count()

    def search(left, depth):
        nonlocal best
        if not left:
            best = depth
            return
        budget = best - depth - 1
        n = left.bit_count()
        if n > budget * largest or seen.get(left, best) <= depth:
            return
        seen[left] = depth

        # Each packed element requires a distinct set.
        pool = left
        count = 0
        while pool:
            pool &= compatible[pool & -pool]
            count += 1
            if count > budget:
                return

        gain = 0
        for s in sets:
            size = (s & left).bit_count()
            if size > gain:
                gain = size
                if gain == largest:
                    break
        if n > budget * gain:
            return
        if gain == n:
            best = depth + 1
            return

        # Any candidate must leave enough capacity in the other slots.
        limit = (budget - 1) * gain
        children = sorted({left & ~s for s in choices[left & -left]},
                          key=int.bit_count)
        kept = []
        for child in children:
            if child.bit_count() > limit:
                break
            if any(child & prev == prev for prev in kept):
                continue
            kept.append(child)
            search(child, depth + 1)
            if best <= depth + max(count, (n + gain - 1) // gain):
                return

    search(full, 0)
    return forced + best


def solve(data):
    tokens = iter(map(int, data.split()))
    answers = []
    for _ in range(next(tokens)):
        u, m = next(tokens), next(tokens)
        sets = []
        for _ in range(m):
            mask = 0
            for _ in range(next(tokens)):
                mask |= 1 << next(tokens)
            sets.append(mask)
        answers.append(str(minimum_cover(u, sets)) + "\n")
    return "".join(answers)


def main(input_dir=Path("/input"), output_dir=Path("/output")):
    files = [p for p in input_dir.glob("*.in") if p.is_file()]
    if len(files) == 1:
        source = files[0]
        result = solve(source.read_bytes())
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / source.with_suffix(".out").name).write_text(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
