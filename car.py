class Car:
    wheels = 4
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
    def __str__(self):
        s = ""
        s+= f"Model: {self.model}\n"
        s+= f"Year: {str(self.year)}\n"
        s+= f"color: {self.color} \n"
        s+= f"For sale: {str(self.for_sale)}"
        return s
    def drive(self):
        print(f"you drive the {self.color} {self.model}")
    def stop(self):
        print(f"you stop the {self.color} {self.model}")