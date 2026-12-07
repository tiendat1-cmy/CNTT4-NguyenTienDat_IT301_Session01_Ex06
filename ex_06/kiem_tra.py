
from chia_lo import split_batches, COMPLEXITY

def test_1():
    assert split_batches(10000, 500) == (5, 313)
    print("Test 1: PASS - 10.000 don")

def test_2():
    assert split_batches(1000, 500) == (1, 500)
    print("Test 2: PASS - 1.000 don")

def test_3():
    assert split_batches(300, 500) == (0, 300)
    print("Test 3: PASS - 300 don")

def test_4():
    assert split_batches(1000000, 500) == (11, 489)
    print("Test 4: PASS - 1.000.000 don")

def test_5():
    assert COMPLEXITY == "O(log n)"
    print("Test 5: PASS - Big-O")

def test_6():
    assert split_batches(100, 0) is None
    print("Test 6: PASS - Capacity khong hop le")

if __name__ == "__main__":
    test_1()
    test_2()
    test_3()
    test_4()
    test_5()
    test_6()

    print("\nDa vuot qua ca 6 bai kiem tra!")
