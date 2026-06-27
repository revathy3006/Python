
#Day 5 29/3/26
#defining function
'''def func1():
    print("My first function")
    c=10
    #print(c)
    return c

#calling function
#func1()
#function retruing value
v=func1()
print(v)

#
def func2(x,y):
    z=x+y
    z1=y-x
    return z,z1
x1,y1=10,15
sum,diff = func2(x1,y1)
prod = sum*sum
print(sum,diff)
print(prod)

# function to check if the number is even or odd
def offeven(x):
    if(x%2==0):
        print("Even")
    else:
        print("odd")

num = int(input("Enter a number"))
offeven(num)

#fucntion to sum the elements of list

def fun3(l1):
    res = 0
    for i in l1:
        res+=i
    return res

l1=[8,2,3,0,7]
sum = fun3(l1)
print(sum)

def fun1(name,age=40):
    print(name,age)


#fun1("Emma",25)
fun1(name="abc",age=25)
#fun1(name="abc",25) # error poistinal arguments missing
fun1("rev") # if not providing tehe value, defalut value to be taken
fun1(40,20) # can pass any datatype
fun1(20,"sget") # maps the values to the keys in order

#if the no of arguments not sure, infinite
def myFun(*argv):
    for arg in argv:
        print(arg)

myFun("Hello","my","world","dgfg","fgfdg","fgfdg")

# to find the area of circle with radius A=r
import math
r=20
area = math.pi*r*r
print(area)

#ceiling(round to next) and flooring(before number)
import math
a=2.3
print("Celing of a - ",math.ceil(a))
print("Flooring of a - ",math.floor(a))

# random number - to generate random number
import random
random.seed(3)
print(random.random()) # with seed generates same number always irrespective of execution
random.seed(3)
print(random.random())
print(random.random())# every time generates differenet number

import random
l1=[1,2,3,4,5,6]
print(random.choice(l1)) # pick the random element from list

# generate random number between 5 and 20
print(random.randint(5,20))


# shuffle the element of list
import random
l1=[1,4,5,8,9]
print("original list",l1)
random.shuffle(l1)
print("After shuffle",l1)
print(random.triangular(3,7)) # retruns random floating number b/w the given range
print(random.uniform(5,8)) # returns random floating number

#import a python file in another python file
import Prg1
Prg1.greetingsprint("Revathy")
Prg1.greet()

#Day 6 29/3/26

#nested function
def ofun(a,b): # outer function , go to return step and calls inner function
    def ifun(c,d): # inner function , this will be called from return of outer fn
        return c+d
    return ifun(a,b)

res = ofun(5,10)
print(res)


# use *args for more no of arguments,
def dispPerson(**args):
    for argv in args:
        print(argv

dispPerson(name ="reva",age ="25")

def add(a,b):
    return a+5,b+5

res = add(3,2)
print(res)   # return as tuples

def swap(a,b):
    temp = a
    a=b
    b=temp

    return(a,b)
# swap two numbers
a=5
b=9
a,b=b,a
print(a,b)'''
