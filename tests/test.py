from mypackage import myModule

def test_top_n():
    """
    Test the top_n function from myModule.
    """
    assert myModule.top_n([1, 2, 3, 4, 5], 3) == [5, 4, 3], "Test case 1 failed"
    assert myModule.top_n(['apple', 'banana', 'cherry', 'date'], 2) == ['date', 'cherry'], "Test case 2 failed"
    assert myModule.top_n([10, 20, 30, 40, 50], 4) == [50, 40, 30, 20], "Test case 3 failed"
    