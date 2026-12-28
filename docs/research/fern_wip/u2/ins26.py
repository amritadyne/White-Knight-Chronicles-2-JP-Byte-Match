import ins25; from ins25 import *
X.clear()
IN2.update({'b1':'u32 b = (u32)t; t = (u16*)(b + pos * 2); '+mv('t'),
'b2':'u32 b = (u32)t; b += pos * 2; t = (u16*)b; '+mv('t'),
'b3':'int b = (int)t; t = (u16*)(b + pos * 2); '+mv('t'),
'b4':'u32 b = (u32)t; u32 o = pos * 2; t = (u16*)(b + o); '+mv('t'),
'b5':'const u32 b = (u32)t; u16* p = (u16*)(b + pos * 2); t = p; '+mv('t')})
if __name__=='__main__':
    for i in ('b1','b2','b3','b4','b5'):
        for f in (('y','yy','-'),('y','y','k')):
            for m in ('nn','eq','-'):
                for o in ('-','a'):
                    for l in ('a','u','nx'):
                        try: X[i,f,m,o,l]=rp(base(*f),(HD0,KO[o]),(T1,IN2[i]),(L,KL[l]),*UPF['r'],*NN[m])
                        except AssertionError: pass
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(st,X),key=lambda z:(z[0],z[3]!='AI'))
    print(len(Z))
    for z in Z[:9]: print(*z)
    if Z[0][0]==0: open(S+'/bd4e.cpp','w').write(X[Z[0][1]])
