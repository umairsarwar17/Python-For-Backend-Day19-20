warehouse1 = {"laptop", "mobile", "tablet"}
warehouse2 = {"mobile", "camera", "laptop"}

available_in_both = warehouse1 & warehouse2
only_in_warehouse1 = warehouse1 - warehouse2

print("Available in both:", available_in_both)
print("Only in warehouse 1:", only_in_warehouse1)
