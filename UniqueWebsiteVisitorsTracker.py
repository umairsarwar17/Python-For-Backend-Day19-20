visitors = set()

while True:
    user = input("Enter visitor name (or exit): ")
    if user == "exit":
        break
    visitors.add(user)

print("Total Unique Visitors:", len(visitors))
print("Visitors List:", visitors)
