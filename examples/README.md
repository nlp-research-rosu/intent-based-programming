# Examples

Worked demos of the IBP intent-derive → verify → report workflow.

| Dir | Program | What it teaches |
|---|---|---|
| `01-pagination/` | `pagination.py` | Bug: floor division drops the partial last page; repro with `page_count(11, 5)` → `2` (expected `3`). |
| `02-leap-year/` | `dates.py` | Bug: missing Gregorian century exception; `is_leap_year(1900)` → `True` (expected `False`). |
| `03-withdraw/` | `account.py` | Bug: missing precondition on `amount`; `withdraw(100, -50)` silently credits `150` instead of rejecting. |
| `04-clamp-clean/` | `mathutils.py` | Clean result: all seven obligations checked by execution; honest "no defects found." |
| `05-mean-no-false-positive/` | `stats.py` | Clean result + no-false-positive lesson: never hand-model primitives (`mean([1,2])` is `1.5`, not `1`); a `TypeError` on string input is out-of-domain, not a finding. |
