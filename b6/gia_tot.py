def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chặn sớm khi k <= 0 hoặc danh sách rỗng để tránh cắt lát âm (prices[:-2]) trả về sai.
    if k <= 0 or not prices:
        return []

    # Tạo bản sao để giữ nguyên thứ tự gốc của list prices trên trang shop.
    data = list(prices)
    # Giới hạn số lượt Selection sort không vượt quá số phần tử hiện có để tránh IndexError.
    limit = min(k, len(data))

    for i in range(limit):
        min_index = i
        for j in range(i + 1, len(data)):
            if data[j] < data[min_index]:
                min_index = j
        data[i], data[min_index] = data[min_index], data[i]

    return data[:limit]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
