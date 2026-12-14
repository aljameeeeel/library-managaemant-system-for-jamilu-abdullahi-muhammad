borrower = ("John Doe", "B1023", "2025-10-15")
print(borrower)

# Try to modify the tuple
try:
    borrower[0] = "Jane Doe"
except TypeError as e:
    print("Error:", e)

print("Length:", len(borrower))
for item in borrower:
    print(item)