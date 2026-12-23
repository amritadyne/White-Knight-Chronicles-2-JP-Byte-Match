import o8; from o8 import *
o={k:dict(v) for k,v in F.items()}; F.clear()
b=o['00b28360']['001'].replace('n = 0; d = 0; cap = 0;','d = 0; cap = 0; n = 0;',1).replace('u16 fl[128]; u8 z;','u16 fl[128]; u8 z; u16 lst;')
N0='Nd() : st(0), p(0), n(0), id(-1) { a.rsv(6); }'
MB='struct Mt { void* p; u32 n; int id; Mt() : p(0), n(0), id(-1) {} };\n'
NC={'0':N0,'a':'Nd() : p(0), n(0), id(-1) { st = 0; a.rsv(6); }','b':'Nd() : p(0), n(0) { st = 0; id = -1; a.rsv(6); }','c':'Nd() { id = -1; n = 0; p = 0; st = 0; a.rsv(6); }','d':'Nd() { st = 0; id = -1; n = 0; p = 0; a.rsv(6); }','e':'Nd() : id(-1) { st = 0; p = 0; n = 0; a.rsv(6); }'}
for k,n in NC.items():
  for z,ty in enumerate(('u8 st;','bool st;','char st;')):
   for y,pt in enumerate(('void* p; u32 n; int id;','char* p; u32 n; int id;','u32 p; u32 n; int id;')):
    for w,arc in enumerate(('Ar() : cap(0), n(0), d(0) {}','Ar() : cap(0), n(0) { d = 0; }')):
      t=b.replace(N0,n).replace('u8 st;',ty).replace('Ar<El> a; void* p; u32 n; int id;','Ar<El> a; '+pt).replace('Ar() : cap(0), n(0), d(0) {}',arc,1)
      if y==2: t=t.replace('fr(p, n); p = 0;','fr((void*)p, n); p = 0;')
      F.setdefault('00b28360',[]).append((k+str(z)+str(y)+str(w),t))
if __name__=='__main__': main()
