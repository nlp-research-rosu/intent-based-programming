"""Pagination helpers for our list endpoints.

A client browses items page by page. Given the total number of items
available and how many items we show per page, the UI needs to know how
many pages it takes to display *all* of the items so it can render the
right number of page buttons.
"""


def page_count(total_items, per_page):
    """Return the number of pages needed to display all items.

    total_items: total number of items available (>= 0)
    per_page: number of items shown on a single page (>= 1)
    """
    return total_items // per_page
