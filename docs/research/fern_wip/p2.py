import p1; from p1 import *
F.clear()
X={'s':'st = 0;','p':'p = 0;','n':'n = 0;','i':'id = -1;'}
for q in itertools.permutations('spni'):
    F.setdefault('00b28360',[]).append((''.join(q),b0.replace(N0,'Nd() { %s a.rsv(6); }'%' '.join(X[c] for c in q))))
    if q[0]!='s':
        for ini in ('p','n','i','pn'):
            pass
for ini,rest in (('st(0)','pni'),('st(0), p(0)','ni'),('p(0)','sni'),('p(0), n(0)','si'),('st(0), p(0), n(0)','i'),('st(0), n(0)','pi')):
    for q in itertools.permutations(rest):
        F['00b28360'].append((ini[:14]+':'+''.join(q),b0.replace(N0,'Nd() : %s { %s a.rsv(6); }'%(ini,' '.join(X[c] for c in q)))))
F['00b28360'].append(('u',b0.replace('a.rsv(6);','a.rsv(6u);')))
F['00b28360'].append(('U',b0.replace('struct Nd { u8 st;','union B4 { struct { u8 st; u8 fl; u16 g; }; u32 w; };\nstruct Nd { u8 st;')))
F['00b28360'].append(('nw',b0.replace(N0,'Nd() : st(0), p(0), n(0), id(-1) { u32 k = 6; if (a.cap <= k) a.rsv(k); }')))
F['00b28360'].append(('int',b0.replace(N0,'Nd() : st(0), p(0), n(0), id(-1) { a.rsv(6); }').replace('u32 cap; u32 n; T* d;','int cap; int n; T* d;')))
if __name__=='__main__': main()
