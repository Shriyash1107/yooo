# # class Employee:
# #     company="Google"
# #     name="default name"
# #     salary=1000
    
# #     def show(self):
# #         print(f"the name of the employee is {self.name} and the company is {self.company} and the salary is {self.salary}")
# # class coder:
# # #     language="python"
# # #     def printLanguage(self):
# # #         print(f"the language is {self.language}")     
# # # class programmer(Employee,coder):
# # #     company="Youtube"
# # #     def getinfo(self):
# # #         print(f"the name of company {self.company}and he is good with {self.language}")

# # # a=programmer()
# # # b= Employee()
# # # c= coder()


# # # b.show()
# # # a.printLanguage()
# # # a.getinfo()


# # class Employee:
# #     def __init__(self):
# #         print("Constructor of Employee class called")
# #     a=1

# # class programmer(Employee):
# #     def __init__(self):
        
# #         print("Constructor of programmer class called")
# #     b=2
# # class Manager(programmer):
# #     def __init__(self):
# #         super().__init__()
# #         print("Constructor of Manager class called")
# #     c=3   
# # # o=programmer()
# # # # print(o.a,o.b,o.c)    
# # o= Manager()
# # print(o.a,o.b,o.c) 
# # # p=Employee()
# # # print(p.a,p.b,p.c)

# # class Number:
# #     def __init__(self,n):
# #         self.n=n
# #     def __add__(self,num):
# #         return self.n + num.n
# # n= Number(5)

# # m= Number(6)       
# # print(n + m)

# class TwoVector:
#     def __init__(self,i,j):
#         self.i=i
#         self.j=j
#     def show(self):
#         print(f"{self.i}i + {self.j}j")

# class ThreeVector(TwoVector):
#     def __init__(self,i,j,k):
#         super().__init__(i,j)
#         self.k=k
#     def show(self):
#         print(f"{self.i}i + {self.j}j + {self.k}k")

# a= TwoVector(1,2)
# a.show()
# b= ThreeVector(1,2,3)
# b.show()



# class Employee:
#     salary=1000
#     increment=20
#     @property
#     def salaryAfterIncrement(self):
#         return (self.salary + (self.salary*self.increment)/100)
# e= Employee()
# # print(e.salaryAfterIncrement)    
# class Complex:
#     def __init__(self,r,i):
#         self.r=r
#         self.i=i
#     def __add__(self,c):
#         return Complex(self.r + c.r , self.i + c.i)
    
# c=complex(1,2)
# d=complex(3,4)
# print(c+d)    
import random
n= random.randint(1,100)
a=-1
guesses=0
while(a!=n):
 guesses+=1
    
 a = int(input("enter the number:"))
 if (a>n):
  print("lower number please!!")
 elif(a<n):
    print("higher number please!!")
 else:
  print(f"you guessed it right in {guesses} guesses")
