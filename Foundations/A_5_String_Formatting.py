Person={'name':' Jenny', 'age':23};

sentence = 'My name is {} and I am {} years old.' .format(Person['name'],Person['age'])
print(sentence)
sentence1 = 'My name is {0} and I am {1} years old.' .format(Person['name'],Person['age'])
print(sentence1)
sentence3 = 'My name is {0[name]} and I am {1[age]} years old.' .format(Person,Person)
print(sentence3)
sentence4 = 'My name is {0[name]} and I am {0[age]} years old.' .format(Person)
print(sentence4)
sentence5 = 'My name is {name} and I am {age} years old.' .format(name='Pavan',age=28)
print(sentence5)
sentence6 = 'My name is {name} and I am {age} years old.' .format(**Person)
print(sentence6)

tag='h1'
text='Hello Python';
sentence2='<{0}>{1}</{0}>'.format(tag,text)
print(sentence2)



#=============================================================================================================

for i in range(1,11):
    sentence='The Val is {:03}'.format(i)
    print(sentence)

pi=3.14159265

pi_sen='Pi is equal to {:.2f}'.format(pi)
print(pi_sen)


sen4='1 MB is equal to {:,} bytes'.format(1000**2)
print(sen4);

#----------------------------------------------------------------------
import datetime;
my_date=datetime.datetime(2026,11,26,15,12,45)

dateSen='{:%B %d, %Y}'.format(my_date) # check doc for formatting symbolsx
print(dateSen)