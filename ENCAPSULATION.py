class calcluater:
    def__init__(self, a, b):
    self.__b = b  #private variable

    def add(self):
        return self.__a + self.__b
    
    def subtraction(self):
        return self.__a - self.__b
    
    def multiple(self):
        return self.__a * self.__b
    
    def divided(self):
        if self.__b !=0:
            return self.__a / self.__b
        else:
            return "cannot divided by zero"
calc = calcluater(10, 5)
print("a ", calc._a)
print("addition:", calc.add())