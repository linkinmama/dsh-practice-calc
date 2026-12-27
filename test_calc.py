from calc import subtract, add

def test_add():
    assert add(5, 2) == 7

def test_subtract():
    assert subtract(10, 3) == 7  # 当前会失败，因为 calc.py 里减法写错了
