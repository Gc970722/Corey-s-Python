# def hello_func():
#   pass

def hello_func():
  return 'Helo fucntion 😂'

def fun_greet(name):
  return f'hello {name} welcome to Python 🐍';


print(hello_func())
print(fun_greet('Pavan'))

def fun_0(*args,**kwargs):
  print(args)
  print(kwargs)

fun_0("Science","Maths",name='Pavan',age=28)

def fun_1(*args,**kwargs):
  print(args)
  print(kwargs)

courses=("Science","Maths") 
info={'name':'Pavan','age':28}

fun_0(courses,info)
fun_1(*courses,**info)