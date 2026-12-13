class Parrot:

    # class attribute
    species = "bird"

    # instance attribute
    def __init__(self, name, age):
        self.name = name
        self.age = age

# instantiate the Parrot class
blu = Parrot("blu", 10)
lily = Parrot("lily", 15)

# access the class attributes
print("Blu is a {}". format(blu.species))
print("lily is also a {}".format(lily.species))

# access the instance attributes
print("{} is {} years old".format( blu.name, blu.age))
print("{} is {} years old".format( lily.name, lily.age))