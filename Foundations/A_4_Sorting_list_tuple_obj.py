li=[1,12,2,23,3,56,4,67,5,42,6,54,7,90,8,88,9];

s_li=(sorted(li,reverse=True))
print('sorted list' ,s_li)

returnedval = li.sort() # returns none
print('returend val',returnedval)
print('Orginial sorted list',li)


#-----------------------------
tup=(3,8,95,6,7,8,3,23,45,67,34,1,34,10)
s_tup=sorted(tup)
print('Tuple \n \t', s_tup)

#-----------------------
dic={'name':'Pavan', 'Job':'Programming','age':28,'OS':'Windows-11'}
s_dic=sorted(dic) #sorts by keys
print(s_dic)

#----------------------------------
list3=[-6,-7,-2,-1,-4,-3,2,3,1]
s1_li=sorted(list3, key=abs)

print(s1_li)
