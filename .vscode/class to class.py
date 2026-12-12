from abc import ABC, abstractmethod

class Absclass(ABC):

    def PRINT(self, x):
        print("passed value", x)

    @abstractmethod
    def task(self):
        print("we are in abs class")

    class test_class(Absclass):
     def task(self):
        print("we are in test_class")

    obj = test_class()
    test = obj.task()
    test1 = obj.PRINT(100)