from ins20 import *
X.clear()
FM={'a':'int last = size - 1; if (last > 0) { int i = 0; do { %s i++; last = size - 1; } while (i < last); }'%B,
'b':'int i = 0; int last = size - 1; while (i < last) { %s i++; last = size - 1; }'%B,
'c':'int last; for (int i = 0; last = size - 1, i < last; i++) { %s }'%B,
'd':'for (int i = 0; i < (int)size - 1; i++) { %s }'%B,
'e':'for (int i = 0;; i++) { int last = size - 1; if (i >= last) break; %s }'%B,
'f':'int i, last; for (i = 0, last = size - 1; i < last; i++, last = size - 1) { %s }'%B,
'g':'int last; int i = 0; if (i < (last = size - 1)) do { %s i++; } while (i < (last = size - 1));'%B,
'h':'for (int i = 0, last = size - 1; i < last; last = size - 1) { %s i++; }'%B}
sg7=dict(s8=[('w','y','k'),('y','y','k'),('y','yy','-')])
for fk,fv in FM.items():
    for f in (('y','y','k'),('y','yy','-'),('-','-','-')):
        for i in IS:
            for m in ('-','nn','c2'):
                X[fk,f,i,m]=rp(base(*f),(T1,INS[i]),(L,fv),*MM[m])
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(st,X),key=lambda z:(z[0]))
    for z in Z[:14]: print(*z)
