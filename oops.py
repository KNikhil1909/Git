# class Person:
    # def __init__(self,name,age):
    #     # print('this is a constructor')       
    #     self.name=name
    #     self.age=age

    # species='Human'
    # @classmethod
    # def species(cls):
    #     cls.species=species
    #     print(f'species is {cls.species}')

    # # def set_name(self,name):
    #     self.name=name
    #     # print(f'Name is {name}')

    # def set_age(self,age):
    #     self.age=age
    #     # print(f'{self.name}`s age is {age}')

    # def show_details(self):
    #     print(f'your name is {self.name} and your age is {self.age}')

# ajith=Person()
# ajith.species()

# obj1=Person('John',25)
# # obj1.set_name('John')
# # obj1.set_age(25)
# # print(obj1.name)
# # print(obj1.age)
# obj1.show_details()


# class Laptop:
#     def __init__(self,brand,processor,RAM):
#         self.brand=brand
#         self.processor=processor
#         self.RAM=RAM

#     def specs(self):
#         print(f'specs are {self.brand,self.processor,self.RAM}')

#     def on_it(self):
#         brand=self.brand
#         if brand=='dell':
#             print('use custom keys for dell laptops')
#         elif brand=='lenovo':
#             print('use power keys')

# lap1=Laptop('lenovo',664,'8GB')
# lap1.specs()
# lap1.on_it()

        
# sign= lambda num: f'{num} is +ve' if num>0 else ('num is zero' if num==0 else 'num is -ve')
# print(sign(-8.2))
# def product(n1,n2):
#     def single():
#         return n1*n2
#     return single


# print(product(8,7)())
# class species:
#     def Human():



# class Animals:
#     # animal='Tiger'
#     # @classmethod
#     def ss(self):
#         self.Animal='cheetah'
#         print(self.Animal)
#         self.inst()

#     def inst(self):
#         self.some='cat'
#         print(self.some)

# # Animals.ss()
# o=Animals()
# o.ss()



# class Laptop:
#     def __init__(self,brand,processor,RAM):
#         self.brand=brand
#         self.processor=processor
#         self.RAM=RAM

#     def show_specs(self):
#         print(self.brand,self.processor,self.RAM )



# def split_funct(s):
#     words=[]
#     word=''
#     for i in s:
#         if i==' ':
#             words+=[word]
#             word=''
        
#         else:
#             word+=i

#     if word==' ':
#         pass
#     else:
#         words+=[word]
#     return words

# s='python is a interpreting language'
# res1=split_funct(s)
# print(res1)

# class bank:
#     @classmethod
#     def mobile(cls,obj):
#         cls.number=630356
#         print(obj.id)

#     def cust(self):
#         self.id=132
#         # print(self.number)
# b=bank()
# b.cust()  


# bank.mobile(b)

# b.cust()  

# print(type(b))

# l=[29,23,19,17,13,11,7,5,3,2]
# for i in range(1,len(l)):
#     for j in range(i):
#         print(l[j],end=' ')
#         n=l[j]
#         l.pop(j)
#         # n=l[j]
#     print()
#     l.append(n)





