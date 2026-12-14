borrowed_books = [23, 19, 31, 27, 22, 30, 25]
print("Original list:", borrowed_books)

# Weeks 2 to 5 = indexes 1 to 4
mid_weeks = borrowed_books[1:5]
print("Weeks 2-5:", mid_weeks)

# Replace week 1 = index 0
borrowed_books[0] = 20
print("Updated list:", borrowed_books)
print("Sliced portion:", mid_weeks)