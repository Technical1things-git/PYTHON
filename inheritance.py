class animal:
    def name(self, name):
        """
        type fuction: name
        type name: char
        rtype: function
        """
        return "this is " + name


class dog(animal):
    def sounds(self, name="dog"):
        a = self.name(name)
        return a + "dog is barking"


b = dog()
print(b.sounds())


class cat(animal):
    def sounds(self, name="cat"):
        a = self.name(name)
        return a + "cat is meow meow"


b = cat()
print(b.sounds())
