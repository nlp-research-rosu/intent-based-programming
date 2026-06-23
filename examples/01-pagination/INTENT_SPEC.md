# INTENT_SPEC.md — pagination

## Source
`pagination.py` — `page_count(total_items, per_page)`

## Intent Evidence
- Module docstring: "the UI needs to know how many pages it takes to display *all* of the items"
- Function docstring: "Return the number of pages needed to display all items."
- Parameter contracts: `total_items >= 0`, `per_page >= 1`

## Obligations

### O-1: All items must fit on returned pages
Every item must appear on some page. If `total_items` is not an exact multiple of `per_page`,
the last page is partially full — but it still exists. The number of pages returned must be
sufficient to display every item.

**Formal:** `page_count(n, p) * p >= n` for all `n >= 0`, `p >= 1`.

Equivalently: `page_count(n, p) == ceil(n / p)`.

### O-2: Zero items → zero pages
`page_count(0, p) == 0` for any valid `p`.

### O-3: Exact multiples
`page_count(n, p) == n // p` when `n % p == 0`.

### O-4: Partial last page rounds up
`page_count(n, p) == (n // p) + 1` when `n % p != 0`.
