my_tuple = ()
print(my_tuple)

my_tuple = (6, 4, 8)
print(my_tuple)

my_tuple = (2,"Hello", 4.5)
print(my_tuple)

my_tuple = ("mouse", [8, 6 ,3], (4,1,7))
print(my_tuple)

my_tuple = ('p','e','r','m','i','t')
print(my_tuple[0])
print(my_tuple[5])

print("Sliced ", my_tuple[1:4])

for letter in (my_tuple):
    print("Hello", letter)

n_tuple = ("mouse", [8, 6, 3], [4, 1, 7,])

print(n_tuple[0][2])
print(n_tuple[2][1])