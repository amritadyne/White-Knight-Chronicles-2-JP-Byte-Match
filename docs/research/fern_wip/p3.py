import p1; from p1 import *
F.clear()
X={'s':'st = 0;','p':'p = 0;','n':'n = 0;','i':'id = -1;','a':'a.z();'}
b1=b0.replace('Ar() : cap(0), n(0), d(0) {}','Ar() {} void z() { cap = 0; n = 0; d = 0; }',1)
for q in ('spani','psani','apsni','pasni','spnai','sapni','aspni','spain'):
    for v in range(4):
        t=b1.replace(N0,'Nd() { %s a.rsv(6); }'%' '.join(X[c] for c in q))
        if v&1: t=t.replace('u8 st;','int st:8; int zz0:0;') if 0 else t.replace('st = 0;','st = false;').replace('u8 st;','bool st;')
        if v&2: t=t.replace('void* p; u32 n; int id;','u32 p; u32 n; int id;').replace('fr(p, n); p = 0;','fr((void*)p, n); p = 0;')
        F.setdefault('00b28360',[]).append((q+str(v),t))
if __name__=='__main__': main()
