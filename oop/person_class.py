class Person:
    __name = "Sohail Khan"

    # private function when we add __ at start
    def __hello(self):
        print('Hello ', self.__name)

    def welcome(self):
        self.__hello()

per = Person()
print(per.welcome())
