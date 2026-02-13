# def isPrime(num):
#     if num<2:
#         return False
#     for i in range(2,num):
#         if num%i==0:
#             print('not a prime')
#             break
#     else:
#         print('prime')
    
# isPrime(7)
s='python is a compiling languages'
d1={}
word='' 
words=[]
for i in s:
    if i==' ':
        if word!='':
            words.append(word)
            word=''

    else:
        word+=i

if word!='':
    words.append(word)

print(words)

for i in words:
    count=0
    for j in i:
        count+=1

    exists=False
    for k in d1:
        if count==k:
            exists=True
            break
    if not exists:
        d1[count]=[]
    d1[count].append(i)

print(d1)     





# class Info:
#     def __init__(self):
#         self.name = 'Apple'
    
    

#     def wish(self):
#         print(f'hello {self.name}')

# obj1=Info()
# # obj1.init()
# obj1.wish()