from ins20 import *
X.clear()
FM={'a':'for (u32 i = 0; (int)i < size - 1; i++) { %s }'%B,
'b':'if (size - 1 > 0) { u32 i = 0; do { %s i++; } while ((int)i < size - 1); }'%B,
'c':'for (long i = 0; i < size - 1; i++) { %s }'%B,
'd':'if (0 < size - 1) { u32 i = 0; do { %s i++; } while ((int)i < size - 1); }'%B,
'e':'if (size - 1 > 0) { unsigned long i = 0; do { %s i++; } while ((long)i < size - 1); }'%B}
for fk,fv in FM.items():
    for f in (('y','y','k'),('y','yy','-'),('-','-','-')):
        for i in IS:
            for m in ('-','nn','c2'):
                X[fk,f,i,m]=rp(base(*f),(T1,INS[i]),(L,fv),*MM[m])
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(st,X),key=lambda z:(z[0]))
    for z in Z[:14]: print(*z)
