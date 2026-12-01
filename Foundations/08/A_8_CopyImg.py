with  open ( '08/lion.png', 'rb') as rf:
    with open ( '08/my_cp.png', 'wb') as wf:
        chunk_size = 1024;
        rf_chunk = rf.read(chunk_size)
        while len(rf_chunk) > 0:
            wf.write(rf_chunk)
            # print(len(rf.read(chunk_size)))
            rf_chunk = rf.read(chunk_size)