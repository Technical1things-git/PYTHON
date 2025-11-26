class A:
    def add(self, a, b):
        print(self.sub)
        return a + b
    def sub(self, a, b):
        return a - b

obj = A()
c= obj.add(15, 30)
print(c)