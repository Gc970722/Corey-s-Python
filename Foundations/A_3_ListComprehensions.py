nums=[1,2,3,4,5,6,7,8,9,10]

my_list=[];
for n in nums:
    my_list.append(n)

print(my_list)

my_list1=[n for n in nums]
print(my_list1)

my_list2=[n*n for n in nums]
print(my_list2)


my_list3=list(map(lambda n: n*n, nums))

print(my_list3)

#========================================
filteredList=[n for n in nums if n%2==0]
filteredListlambda=list(filter(lambda n : n%2==0, nums))

print(filteredList)
print(filteredListlambda)

#===============================================
my_list4=[]
for l in 'abcd':
    for n in range(4):
        my_list4.append((n,l))

print(my_list4)

my_list4a=[(l,n) for l in 'abcd' for n in range(4)]
print(my_list4a)

#-------------------------------------------------------------
#Dict 
small=['a','b','c','d','e','f'];
caps=['A','B','C','D','E','F'];
print(list(zip(caps,small)))

my_dict={}
for c,s in zip(caps,small):
    my_dict[c]=s;

print(my_dict)

my_dicta={c:s for c,s in zip (caps,small) if c!='C'}
print(my_dicta)


#----------------==============================---------------------
#set
nums2=[1,2,2,2,1,1,1,2,3,3,4,5,10,6567,8,56,56,8,743,3,6,7,8,9,7,9,7,8,0];
my_set= set();
for n in nums2:
    my_set.add(n)

print(my_set)

my_set2={n for n in nums}
print(my_set2)



#================================================
# generator expressions
def gen_func():
    for n in nums:
        yield n*n;

my_gen=gen_func();

for i in my_gen:
    print( i)

my_gen2=(n*n for n in nums)

for i in my_gen2:
    print(i)