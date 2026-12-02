from functools import lru_cache


def clean_values(values):
    """List mệnh giá hợp lệ (số nguyên dương), mỗi mệnh giá một lần, xếp tăng dần."""
    cleaned = []
    for value in values:
        if isinstance(value, int) and not isinstance(value, bool) and value > 0:
            if value not in cleaned:
                cleaned.append(value)
    cleaned.sort()
    return cleaned


def count_pay_ways_v1(amount, values):
    """Số cách ghép đúng amount (nghìn đồng) từ các mệnh giá trong values, mỗi mệnh giá dùng bao nhiêu thẻ cũng được, không kể thứ tự."""
    if not isinstance(amount, int) or isinstance(amount, bool):
        return 0
    if amount < 0:
        return 0
    if amount == 0:
        return 1

    coins = clean_values(values)
    if not coins:
        return 0

    @lru_cache(maxsize=None)
    def count_from(index, remaining):
        if remaining == 0:
            return 1
        if index == len(coins):
            return 0

        total = 0
        coin = coins[index]
        for used in range(remaining // coin + 1):
            total += count_from(index + 1, remaining - used * coin)
        return total

    return count_from(0, amount)


def count_pay_ways_v2(amount, values):
    """Cùng kết quả với count_pay_ways_v1, cài theo giải pháp thứ hai."""
    if not isinstance(amount, int) or isinstance(amount, bool):
        return 0
    if amount < 0:
        return 0
    if amount == 0:
        return 1

    coins = clean_values(values)
    dp = [0] * (amount + 1)
    dp[0] = 1

    for coin in coins:
        for total in range(coin, amount + 1):
            dp[total] += dp[total - coin]

    return dp[amount]


def pay_ways_message(amount, values):
    """Thông báo cho người dùng, dùng giải pháp đã chọn."""
    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        return "Số tiền không hợp lệ."

    coins = clean_values(values)
    ways = count_pay_ways_v2(amount, coins)

    if ways == 0:
        return f"Không ghép được {amount} nghìn đồng từ các thẻ hiện có."

    coin_text = ", ".join(str(coin) for coin in coins)
    return (
        f"Có {ways} cách ghép {amount} nghìn đồng "
        f"từ các thẻ {coin_text}."
    )


if __name__ == "__main__":
    print(pay_ways_message(100, [10, 20, 50]))
    print(pay_ways_message(100, [50, 20, 10, 20]))
    print(pay_ways_message(35, [10, 20]))
    print(pay_ways_message(60, [0, -10, 20, 30]))
    print(pay_ways_message(0, [1, 2, 5]))
    print(pay_ways_message(1000, [1, 2, 5, 10, 20, 50]))
