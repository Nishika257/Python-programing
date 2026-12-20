import random
fname = ['John', 'jane', 'corey', 'Travis', 'Dave', 'neil', 'sam', 'steve', 'tom', 'arya', 'Robert', 'kurt']

lname = ['smith', 'Doe', 'Davis', 'jenkins', 'stuart', 'Jacobs', 'Wright', 'Jefferson']

streets_name = ['Main', 'high', 'pearl', 'Maple', 'park', 'Oak', 'pine', 'cedar', 'Elm']

fake_cities = ['Metropolis', 'Eerie', "King's Landing", 'sunnydale','bedrock','South park', 'morder' ]

states = ['Goa', 'Maharastra', 'Utter Pradesh', 'Bihar', 'karnatka', 'kalera', 'Assam']

class Name:
    def __init__(self,num=1):
        self.num = num

    def first_name(self):
        for i in range(self.num):
            first = random.choice(fname)
            print(first)

    def last_name(self):
        for i in range(self.num):
            last = random.choice(lname)
            print(last)

    def full_name(self):
        for i in range(self.num):
            first = random.choice(fname)
            last = random.choice(lname)
            print(f'{first} {last}')\

    def full_profile(self):
         for i in range(self.num):
             first = random.choice(fname)
             last = random.choice(lname)
             phone = f'+91-{random.randint(800,999)}{random.randint(800,999)}{random.randint(1000,9999)}'

             street_num = random.randint(100,999)
             street = random.choice(streets_name)
             city = random.choice(states)
             state = random.choice(states)
             zip_code = random.randint(10000, 99999)

             address = f'{street_num} {street} st., {city} {state} {zip_code}'
             email = first.lower() + last.lower() + '@bogusemail.com'
             print(f'{first} {last} \n {address}- Us\n{phone}\n{email}')
             print('-'*30)
         print('*'*30)

num = int(input("NUmber of profiles you want to create :"))
ob = Name(num)
print("\nRandom First Names :")
ob.first_name()
print("\nRandom Last name :")
ob.last_name()
print("\nRandon full names :")
ob.full_name()
print("\nRandom Profiles :")
ob.full_profile()