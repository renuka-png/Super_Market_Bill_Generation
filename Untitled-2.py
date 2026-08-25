#a=("hello world")
#print(type(a))

'''a=4
b=5
c=a+b
print(c)

a,b=2,3
c=4
print(a+b*c)

a=100/0.5
a+=100
a-=50
a*=5
print("final result:",a)
'''
#food=input('food:')
#eat="yes" if food=='cake' else "no"
#print(eat)



#age=int(input("age:"))
#vote=("yes","no") if age<=18 else 'no'
'''
a,b=6,"2"
c=int(b)
sum=a+c
print(sum)
name=input("enter name:")
age=int(input("enter age:"))
marks=float(input("enter marks:"))
print("welcom",name)
print("age=",age)
print("marks=",marks)

a=int(input("enter first:"))
b=int(input("enter second:"))
sum=(a+b)
print(sum)

side=float(input("enter square side:"))
area=side*side
print(area)


first=float(input("enter number1:"))
second=float(input("enter number2:"))
avg=first+second/2
print(avg)


a=int(input("enter 1:"))
b=int(input("enter 2:"))
if a>=b:
    print(True)
else:
    print(False)
    
name="hello.\thello we are."
print(name)

a="hi, $iam"
print(a.count("$"))


marks=int(input("enter marks:"))
if  marks>=90:
    grade="A"
elif 90>marks>=80:
    grade="B"
elif 80>marks>=70:
    grade="C"
else:
    grade="D"
print("grade of  the student",grade)

a=int(input("enter number:"))
if a%2==0:
    print('even')
else:
    print('odd')

a=int(input("enter1:"))
b=int(input("enter2:"))
c=int(input("enter3:"))
if a>=b:
    print('largest')
elif b>=c:
    print(" second largest")
else:
    print('no')

a=int(input("enter a value:"))
if  a%7==0:
    print('ok')
else:
    print('sorry')

    #lists
student=["renuka",99.99,"hyd"]
print(student[0])
student[0]='ram'
print(student)

a=[]
name1=str(input("enter movie1:"))
name2=str(input("enter movie2:"))
name3=str(input("enter movie3:"))
a.append(name1)
a.append(name2)
a.append(name3)
print(a)

list1=[1,2,1]
copy_list1=list1.copy()
copy_list1.reverse()
if(copy_list1==list1):
    print("is palindrom")
else:
    print("is not")

#tuples
tup=["c"," d", "a", "a", "b", "b", "a"]
tup.sort()
print(tup)

#dictionary
info= {
    "name":"renuka",
    "subjecta":["python","c","java"],
    "topic":("set","dict"),
    "age":20,
    "is_adult":True,
    12.34:78.0
}
info["name"]=23
info["surname"]="pani"
print(info)

student={
    "name":"renuka",
    "subject": {
        "phy":90,
        "chem":80,
        "eng":88
    }
}
print(student['subject']['chem'])

student={
    "name":"renuka",
    "subject": {
        "phy":90,
        "chem":80,
        "eng":88
    }
}
#print(list(student.keys()))
#print(list(student.values()))
#print(list(student.items()))
#print(list(student.get("name")))  
student.update({"city":"hyd"})
print(student)

#sets
collections={1,2,2,2,2,"hello","hi","world","world"}
print(collections)
print(len(collections))

cls=set()  #empty set; syntax
cls.add(1)
cls.add(2)
cls.add("renuka")
cls.add((1,2,3))
cls.remove(1)
cls.clear()
print(len(cls))


cls={"renuka","hi","hello"}
cls.pop()
print(cls)

set1={1,2,3}
set2={2,3,4}
#print(set1.union(set2))
print(set1.intersection(set2))
print(set1)


dict = {
    "cat":"a small animal",
    "table" : ["a  piece of furniture","list of facts&figures"]
}
print(dict)

subjects={
    "python","java","c++","python","javascript","java","python","java","c++","c"
}
print(len(subjects))

marks={}
x=int(input("enter python: "))
marks.update({"python":x})
x=int(input("enter java: "))
marks.update({"java":x})
x=int(input("enter c: "))
marks.update({"c":x})
print(marks)

val={("float",9.0),("int",9)}
print(val)

#loops in python
#while loop
count=1
while count<=5:
    print("hello")
    count+=1
print(count)

i=5
while i>=1:
    print(i)
    i-=1
#practice
i=1
while i<=100:
    print(i)
    i+=1

i=100
while i>=1:
    print(i)
    i-=1

n=int(input("enter num:"))
i=1
while i<=10:
    print(n*i)
    i+=1

nums=[1,4,9,16,25,36,49,64,81,100]
x=36
idx=0
while idx<len(nums):
    if (nums[idx]==x):
        print("found at idx",idx)
    else:
        print("finding..")
    #print(nums[idx])
    idx+=1


#break & continue
i=1
while i<=5:
    print(i)
    if (i==3):
        #break 
        continue #skip
    i+=1

str="renuka"
for char in str:
    if (char=='u'):
        print("u found")
        break
    print(char)
print("END")

list=(1,4,9,16,25,36,49,64,81,100)
x=49
idx=0
for val in list:
    if(val==x):
        print(" num found at idx",idx)
        break
    idx+=1
 
#for  i in range(1,101):
 #   print(i)

#for i in range(100,0,-1):
 #   print(i) 

n=int(input("ente num:"))
for i in range(1,11):
    print(n*i)    
   
for i in range(10):
    pass   
print("ok")

n=5
sum=0
for i in range(1,n+1):
    sum+=i
print("sum=",sum)

list=[1,2,1]
copy_list=list.copy()
copy_list.reverse()
if copy_list==list:
    print("is palindrom")
else:
    print("not")

n=5
fact=1
for i in range(1,n+1):
    fact*=i
print("factorial=",fact)

a=6
b=4
c=a+b
print(f'{a}+{b}={c}')

def cal_sum(a,b):
    sum=a+b
    print(sum)
    return sum
cal_sum(2,3)

def print_hello():
    print("hello")
print_hello()

def cal_avg(a,b,c):
    sum=a+b+c
    avg=sum/3
    print(avg)
    return avg
cal_avg(98,97,95)

def sum(b,a=2):
    print(a*b)
    return(a*b)
sum(2)

def cal_list():
    list=[1,2,3,4]
    print(len(list))
    return list
cal_list()

def print_list():
    list=[1,2,3,4,5]
    print(list)
    return list
print_list()

def fact_num(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)
    return fact
fact_num(5)

def converter(usd_val):
    ind_val=usd_val*83
    print(usd_val,"USD=",ind_val,"IND")
    return ind_val
converter(73)


n=input("enter num or word:")
if n==n[::-1]:
    print("pal")
else:
    print("no")

#recursion
def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)
    print("end")
show(3)

def fact(n):
    if(n==0 or n==1):
        return 1
    return n*fact(n-1)
print(fact(8))

def cal_sum(n):
    if (n==0):
        return 0
    return cal_sum(n-1)+n
print(cal_sum(10))

def print_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)
list1=[1,2,3,4,5]
print_list(list1)

#file i/o
f=open("Untitled-1.txt","r")
data=f.read()
print(data)
print(type(data))
f.close()

with open("practice.txt","w") as f:
    f.write("hi everyone\nwe arelearning file i/o\n")
    f.write("using java.\ni like programming in java.")

#OOPS IN PYTHON
class student:
    name="renuka"
s1=student()
print(s1.name) 
s2=student()
print(s2.name)  

class car:
    color="blue"
    model="sony"
car1=car()
print(car1.color)
print(car1.model)


#constructor
class student():
    #default constructor
    def __init__(self):
        pass
    #parameterized  constructors
    def __init__(self,fullname,marks):
        self.name=fullname
        self.marks=marks
        print("i am renuka")
s1=student("renuka",99)
print(s1.name,s1.marks)
s2=student("mounika",98)
print(s2.name,s2.marks)

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        sum=0
        for val in self.marks:
            sum+=val
        print("hi",self.name,"your avg score is :", sum/3)
s1 = Student("renuka",[99, 98, 97])
s1.get_avg()
s1.name="ironman"
s1.get_avg()

#abstraction
class car:
    def __init__(self):
        self.acc=False
        self.brk=False
        self.clutch=False
    def start(self):
        self.clutch=True
        self.acc=True
        print("car started..")
car1=car()
car1.start()

class account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc
        #debit method
    def debit(self,amount):
        self.balance -= amount
        print("Rs.",amount,"was  debited")
        print("total balance=",self.get_balance())
    def credit(self,amount):
        self.balance += amount
        print("Rs.",amount,"was  credited")
        print("total balance=",self.get_balance())
    def get_balance(self):
        return self.balance
acc1=account(10000,12345)
acc1.debit(1000)
acc1.credit(500)
acc1.debit(600)
acc1.credit(700)

class student:
    def __init__(self,name):
        self.name=name
s1=student("renuka")
print(s1.name)
del s1.name
print(s1.name)

#inheritance
class car:
    @staticmethod
    def start():
        print("car started..")
    @staticmethod
    def stop():
        print("car stopped.")
class ToyotaCar(car):
    def __init__(self,name):
        self.name=name
car1=ToyotaCar("fortuner")
car2=ToyotaCar("prius")
print(car1.start())

#single
class A:
    varA="welcome to class A"

class B:
    varB="welcome to class B"
class C(A,B):
    varC="welcome to class C"
c1=C()
print(c1.varC)
print(c1.varB)
print(c1.varA)

#property
class student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
        self.percentage=str((self.phy+self.chem+self.math)/3) +"%"
s1=student(98,97,99)
print(s1.percentage)
'''
