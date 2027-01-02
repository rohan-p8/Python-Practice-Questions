
class A:

    a = 10             # public
    _b = 20         # protected
    __c = 30         # private

    def show(self):
        print("a = ",self.a)
        print("b = ",self._b)
        print("c = ",self.__c)

obj = A()
obj.show()

print("Outside class: a = ",obj.a)
print("Outside class: b = ",obj._b)
print("Outside class: c = ",obj.__c)    # we cannot access private variable outside the class, it will give error