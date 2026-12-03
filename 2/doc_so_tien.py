"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    if len(digits) == 0:
        return None
    if len(digits) == 1:
        if digits not in DIGITS:
            return None
        return DIGITS.index(digits)
    prefix_value = digits_value(digits[:-1])
    last_char = digits[-1]
    if prefix_value is None or last_char not in DIGITS:
        return None
    return prefix_value * 10 + DIGITS.index(last_char)

def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    if not isinstance(text, str):
        return None

    cleaned = text.strip()
    if not cleaned:
        return None
    if cleaned.endswith("đ"):
        cleaned = cleaned[:-1].rstrip()
        if not cleaned:
            return None
    if "," in cleaned or "-" in cleaned:
        return None
    groups = cleaned.split(".")
    for idx, group in enumerate(groups):
        if len(group) == 0:
            return None
        for ch in group:
            if ch not in DIGITS:
                return None
        if idx == 0:
            if not (1 <= len(group) <= 3):
                return None
        else:
            if len(group) != 3:
                return None
    joined_digits = "".join(groups)
    return digits_value(joined_digits)
def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    if len(texts) == 0:
        return (0, 0)
    rest_total, rest_invalid = total_amounts(texts[1:])
    parsed = parse_amount(texts[0])
    if parsed is None:
        return (rest_total, rest_invalid + 1)
    return (parsed + rest_total, rest_invalid)


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))