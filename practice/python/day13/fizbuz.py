def fizbuz():
    fiz=[]
    buz=[]
    fizbuz=[]
    for i in range(1,16):
        if i%3==0:
            fiz.append(i)

        if i%5==0:
            buz.append(i)

        if i%3==0 and i%5==0:
            fizbuz.append(i)

    print(f"fiz:- {fiz}\nbuz:- {buz}\nfizbuz:- {fizbuz}")

fizbuz()
