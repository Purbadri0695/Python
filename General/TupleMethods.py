a = (1,45,342,3424,False, "Rohan", "Shivam")
print(a)
no = a.count(45)
print(no)

i = a.index(45)
print(i)



# create a tuple
t = (3, 1, 4, 1, 5, 9, 2, 6, 5)

# 👉 Two built-in tuple methods:
# count(x) → number of occurrences of x in the tuple
cnt = t.count(1)         # cnt = 2

# index(x[, start[, end]]) → first index of x, raises ValueError if not found
idx = t.index(5)         # idx = 4

# 🔧 Common built-in functions/operators usable on tuples:

length = len(t)          # total elements: 9
smallest = min(t)        # 1
largest = max(t)         # 9
sorted_list = sorted(t)  # returns a sorted list: [1,1,2,3,4,5,5,6,9]
# note: sorted() returns a list, not a tuple

replicated = t * 2       # duplicates sequence: (3,1,4,...,6,5, 3,1,4,...)
concat = t + (7,8)       # joins tuples: (3,1,4,...,5,7,8)

# Other useful Python sequence utilities:
rev_iter = reversed(t)   # iterator that yields elements in reverse
has_6 = 6 in t           # True if element exists
all_nonzero = all(t)     # False if any element is falsy (here True)
any_gt5 = any(x > 5 for x in t)  # True if any element >5
enum = list(enumerate(t))  # [(0,3), (1,1), ...]
zipped = list(zip(t, sorted_list))  # pairs original with sorted values