class rectangle():
    def __init__(self,l,w):
        self.length = l
        self.width = w

    def rectangle_area(self):
        return self.length * self.width

l = int(input("Enter Lenght of rectangle : "))
w =  int(input("Enter Width of rectangle : "))
newRectangle = rectangle(l,w)
print("DImension of Rectangle - length : %d Width : %d" % (newRectangle.length, newRectangle.width))
print("Area of Rectangle :", newRectangle.rectangle_area())
