
"""
LEGB
Local, Enclosing, Global, Built-in
"""

x= 'gloabl x'

def test():
    global x    # this creates  a new varible in globale scope  try comment  line 7
    y = 'local y';
    x = 'local x'
    print('inside test',y);
    print('inside test',x);

test()
print('out side test :-',x)


def test1():
    a = 'tes1 a';
    def test2():
        nonlocal a;
        a = 'test2 a';
        b = 'test2 b';
        print(b,a)
    test2();
    print(a);

test1()


# Built-in
import builtins;
import sys;

# print(dir(builtins))


#overriding built-in

def my_min(arr):
    if not arr:
        return None
        
    m = arr[0]
    for n in arr:
        if n < m:
            m = n
        print('found less value', n)
    return m



m = min ([1,2,3,4,5,6,7,8,9,10])

print('min:-',m)


# print(dir(sys))
