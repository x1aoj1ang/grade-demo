from grade import grade


def test_good():
    assert grade(85) == "良"


def test_pass():
    assert grade(60) == "及格"


def test_fail():
    assert grade(59) == "不及格"


def test_invalid():
    assert grade(101) == "无效"
