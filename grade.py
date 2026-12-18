def grade(score):
    """把 0 到 100 的整数分数换成等级。"""
    if score < 0 or score > 100:
        return "无效"
    if score >= 90:
        return "优"
    if score >= 80:
        return "良"
    if score >= 60:
        return "及格"
    return "不及格"
