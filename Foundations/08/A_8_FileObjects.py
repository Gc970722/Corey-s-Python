# File Objects

# f = open('A_8_text.txt','r');

# print(f.name, f.mode)

# f.close()


with open ('A_8_text.txt','r') as  f:
    # f_cont= f.read(); # f_cont = f.read(100)
    # print(f_cont)

    # f_cont =f.readline()
    # print(f_cont,end = '')

    # f_cont = f.readlines()
    # print(f_cont, end = '')

    # for line in f:
    #     print(line, end = '')

    size_to_read = 100;
    f_cont = f.read(size_to_read);

    # print(f_cont, end ='')

    # print(f.tell())

    # f.seek(0)
    # f_cont = f.read(size_to_read)
    # print(f_cont, end ='')

    while len (f_cont) > 0:
        print( f_cont, end = '*')
        f_cont = f.read(size_to_read)    

# print(f.closed)


#=======================================================================
# with open( 'A_8_write.txt', 'w') as w :
    # w.write('Pavan')

#======================================================================

with open ('A_8_text.txt','r') as  rf :      # some times for cpoying img use 'rb' 'wb ' b means binary
    with open( 'A_8_write.txt', 'w') as wf :
        for line  in rf : 
            wf.write(line)

            
