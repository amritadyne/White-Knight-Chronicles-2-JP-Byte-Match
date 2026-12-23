import p1; from p1 import *
F.clear()
X={'p':'p = 0;','n':'n = 0;','i':'id = -1;','a':'a.z();'}
b1=b0.replace('Ar() : cap(0), n(0), d(0) {}','Ar() {} void z() { cap = 0; n = 0; d = 0; }',1)
for q in ('psani','spani','pasni','apsni','apnsi','panis','pansi','panis','anpsi','sapni','aspni'):
    for sn,s in (('u','*(u8*)this = 0;'),('m','st = 0;')):
        X['s']=s
        F.setdefault('00b28360',[]).append((q+sn,b1.replace(N0,'Nd() { %s a.rsv(6); }'%' '.join(X[c] for c in q))))
        if q[0]!='a': F['00b28360'].append((q+sn+'2',b1.replace(N0,'Nd() { %s a.rsv(6); }'%' '.join(X[c] for c in q)).replace('Ar() {}','Ar() : d(0) {}').replace('n = 0; d = 0; }','n = 0; }',1)))
if __name__=='__main__': main()
