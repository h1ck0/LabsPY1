BYTES_PER_CHAR = 4

pages = 100
lines_per_page = 50
chars_per_line = 25

book_size = pages * lines_per_page * chars_per_line * BYTES_PER_CHAR

disk_size = 1.44 * 1024 * 1024

books_count = int(disk_size // book_size)

print("Количество книг, помещающихся на дискету:", books_count)
