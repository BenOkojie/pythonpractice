

class Shape:
    colourcode={"BLACK": "\033[0;30m",
    "RED":"\033[0;31m",
    "GREEN": "\033[0;32m",
    "BROWN": "\033[0;33m",
    "BLUE": "\033[0;34m",
    "PURPLE": "\033[0;35m",
    "CYAN": "\033[0;36m",
    "YELLOW": "\033[1;33m",
    "END": "\033[0m"
    }
    def __init__(self,colour,filled):
        
        self.colour=colour
        self.filled = filled

class Circle(Shape):
    def __init__(self, radius,colour,filled):
        self.radius = radius
        super().__init__(  colour,filled)

class Square(Shape):
    def __init__(self,width,colour,filled):
        self.width = width
        super().__init__(  colour,filled)
    def __str__(self):
        s=""
        if self.colour.upper() in Shape.colourcode:
            s+=Shape.colourcode[self.colour.upper()]
        s+=" " + "__"*self.width + " "
        s+= "\n"
        i = 1
        while i < self.width:
            s+="|" + " " *(self.width*2) + "|"
            s+="\n"
            i+=1
        s+="|" + "__"*self.width + "|"
        s+=Shape.colourcode["END"]
        return s
class Triangle(Shape):
    def __init__(self, height,width,colour,filled):
        self.width = width
        self.height=height
        super().__init__(  colour,filled)
    def __str__(self):
        s = " "*int(self.width/2)
        if self.colour.upper() in Shape.colourcode:
            s+=Shape.colourcode[self.colour.upper()]
        
        s += "/\\"
        i = 1
        incr = self.width/self.height
        while i < self.height:
            s+="\n"
            spc = int(incr*i)
            spacing = " "*int((self.width-spc)/2)
            spacing += "/" + " "*spc
            spacing+="\\"
            s+=spacing
            i+=1
        s+="\n"
        spacing = "/" 
        spacing+= "_"*self.width
        spacing+="\\"
        
        s+=spacing
        s+=Shape.colourcode["END"]
       
        return s
triangle = Triangle(5,10,"yellow",True)
square = Square(5,"blue", True)
print(triangle)
print(square)

            

    