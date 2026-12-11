# Find duplicate elements

no = [1,2,3,2,4,1,5]

duplicates = set([x for x in no if no.count(x) > 1])

print(duplicates)