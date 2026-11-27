lst = ['Apple', 'mango', 'banana', 'guava', 'watermelon']

print("length of list:", len(lst))
print("First Element:", lst[0])
print("last element:", lst[-1])

lst.append('papaya')
print("Updated List :", lst)

lst.remove('guava')
print("Updated List :", lst)

lst.sort()
print("Sorted List:", lst)

lst.pop(1)
print("Updated List :", lst)

lst.reverse()
print("Reversed List:", lst)

print("Multiplication on list :", lst * 2)

lst = lst[:4]
print("SLiced List:", lst)

lst.clear()
print("Updated List:", lst)