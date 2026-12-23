import p1,p8; from p8 import *
base=dict(F['00b28360'])['8b']; F.clear()
m=re.search(r'struct Nd \{ (Nd\(\) \{.*?a\.rsv\(6\); \})',base); 
X={'p':'p = 0;','n':'n = 0;','i':'id = -1;','a':'a.z();','s':'st = false;'}
A2='Ar() : cap(0), n(0), d(0) {}'
for k,ty in (('b','bool st; bool fl;'),('u','u8 st; u8 fl;'),('c','bool st; u8 fl;')):
  for q in ('spani','psani','pasni','pansi','panis','apnsi','apsni'):
    t=base.replace(m.group(1),'Nd() { %s a.rsv(6); }'%' '.join(X[c] for c in q)).replace('u8 st; u8 fl;',ty)
    F.setdefault('00b28360',[]).append((k+q,t))
  for l,c in (('0','Nd() : st(false), p(0), n(0), id(-1) { a.rsv(6); }'),('1','Nd() : p(0), n(0), id(-1) { st = false; a.rsv(6); }'),('2','Nd() : p(0), n(0) { st = false; id = -1; a.rsv(6); }'),('3','Nd() : p(0) { st = false; n = 0; id = -1; a.rsv(6); }')):
    F['00b28360'].append((k+l,base.replace(m.group(1),c).replace('u8 st; u8 fl;',ty).replace('Ar() {} void z','Ar() : cap(0), n(0), d(0) {} void z')))
if __name__=='__main__': main()
