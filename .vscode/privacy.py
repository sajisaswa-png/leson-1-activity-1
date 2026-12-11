class myClass:

     __private_var = 27;


     def __private_method(self):
           print("i am inside class",myClass)

     def hello(self):

           print("private variable value",myClass.__private_var)


foo = myClass()
foo.hello()
foo.__private_method()
