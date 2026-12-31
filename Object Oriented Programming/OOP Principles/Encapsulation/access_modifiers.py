class A:

    a = 10                  # public
    _b = "Rohan"            # protected
    __c = "Suhani"          # private

    # def show(self):
    #     print(self.a)
    #     print(self._b)
    #     print(self.__c)

obj = A()

print(obj.a)
print(obj._b)
print(obj.__c)