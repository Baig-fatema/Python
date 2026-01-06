def Pattern(num):
    r=int(num/2)
    spc=" "
    star="*"
    i=1
    while r!=-1:
        spc*=r
        print(spc,star*i)
        i=i+2
        r=r-1
        spc=" "

Pattern(3)                  

