from shop.discount import discounted_total


def test_rounds_each_item_then_sums():
    assert discounted_total([10.05, 10.05], 10) == 18.1


def test_empty_basket():
    assert discounted_total([], 10) == 0
