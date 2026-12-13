class CSSstudent:

    # class variable
    stream = 'cse'

    #the init method or constructor
    def __init__(self, roll):

        #instance varible
        self.roll = roll

    def setAddress(self, address):
        self.address = address

    #retrieves instance variable
    def getAddress(self):
        return self.address

#Driver code
add = CSSstudent(101)
add.setAddress("Pune,Maharashtra")
print(add.getAddress())

# object of CSSstudent class
a = CSSstudent(101)
b = CSSstudent(102)

print(a.stream) # print "cse"
print(b.stream) # print "cse"
print(a.roll)   # print 101

#class variable can be accessed using class
# name also
print(CSSstudent.stream) # print "cse"