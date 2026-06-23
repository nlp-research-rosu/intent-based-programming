from pagination import page_count


def test_full_pages():
    assert page_count(10, 5) == 2
    assert page_count(9, 3) == 3
    assert page_count(100, 10) == 10


def test_no_items():
    assert page_count(0, 5) == 0
