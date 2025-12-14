#A set is a collection of items in Python that is
#  Unordered,Mutable, No duplicate values allowed
my_set = {1, 2, 3, 4}
#Creating Sets
numbers = {10, 20, 30}
names = {"Ali", "Ahmed", "Sara"}
mixed = {1, "hello", True}
s = set()   # correct otherwise ❌ {} creates a dictionary, not a set
#Accessing Set Elements
#You cannot access items by index (no indexing)
for item in numbers:
    print(item)
#Adding & Removing Elements
s.add(50)
s.update([60, 70]) # for multiple elements
#❌ Remove elements
s.remove(20)    # error if not found
s.discard(30)   # no error

#Set Operators.........
#union
A = {1, 2, 3}
B = {3, 4, 5}
print(A | B)

#intersection
print(A & B)
#difference
print(A - B)
#symmetric difference 
print(A ^ B)
#Membership Check
print(3 in A)

'''
| Method      | Use                       |
| ----------- | ------------------------- |
| `add()`     | Add one element           |
| `update()`  | Add multiple              |
| `remove()`  | Remove (error if missing) |
| `discard()` | Remove safely             |
| `clear()`   | Empty set                 |
| `copy()`    | Copy set                  |
'''
