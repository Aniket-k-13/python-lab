set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
set1.update(x for x in set2 if x not in set1)
print(set1)