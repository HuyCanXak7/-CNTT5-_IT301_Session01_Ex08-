def total_pages(n_orders, size):
    # Số trang cần để hiển thị n_orders đơn, mỗi trang size đơn
    if n_orders <= 0:
        return 0
    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    # orders xếp từ cũ đến mới; trả về đơn mới nhất trước.
    if page < 1 or page > total_pages(len(orders), size):
        return []

    start_index = len(orders) - 1 - (page - 1) * size
    page_length = min(size, len(orders) - (page - 1) * size)

    return [
        orders[index]
        for index in range(start_index, start_index - page_length, -1)
    ]


orders = [
    "DH8001",
    "DH8002",
    "DH8003",
    "DH8004",
    "DH8005",
    "DH8006",
    "DH8007",
]
print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
print("Trang 1:", get_page(orders, 1, 3))
print("Trang 2:", get_page(orders, 2, 3))
print("Trang 3:", get_page(orders, 3, 3))
print("Trang 0:", get_page(orders, 0, 3))
print("Trang 4:", get_page(orders, 4, 3))
print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))