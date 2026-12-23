import o9; from o9 import *
b0=b; F.clear()
b0=b0.replace(' z = 0; }',' }',1).replace('void f(Pl** h) { *h = new Pl; }','void f(Pl** h) { Pl* p = new Pl; *h = p; p->z = 0; }')
NC={'0':N0,'a':'Nd() : p(0), n(0), id(-1) { st = 0; a.rsv(6); }','c':'Nd() { id = -1; n = 0; p = 0; st = 0; a.rsv(6); }','e':'Nd() : id(-1) { st = 0; p = 0; n = 0; a.rsv(6); }','f':'Nd() : m() { st = 0; a.rsv(6); }','g':'Nd() : st(0) { a.rsv(6); }','h':'Nd() { rst(); a.rsv(6); } void rst() { st = 0; p = 0; n = 0; id = -1; }','i':'Nd() { rst(); a.rsv(6); } void rst() { p = 0; n = 0; id = -1; st = 0; }','j':'Nd() { p = 0; st = 0; n = 0; id = -1; a.rsv(6); }','k':'Nd() { st = 0; a.rsv(6); } '}
for k,n in NC.items():
  for z,arc in enumerate(('Ar() : cap(0), n(0), d(0) {}','Ar() { d = 0; n = 0; cap = 0; }','Ar() { cap = n = 0; d = 0; }')):
    for y in range(2):
      t=b0.replace(N0,n).replace('Ar() : cap(0), n(0), d(0) {}',arc,1)
      if k in 'fgk':
          t=t.replace('struct Nd {','struct Mt { void* p; u32 n; Mt() : p(0), n(0) {} }; struct Mi { Mt t; int id; Mi() : id(-1) {} };\nstruct Nd {',1) if y else t.replace('struct Nd {','struct Mt { void* p; u32 n; int id; Mt() : p(0), n(0), id(-1) {} };\nstruct Nd {',1)
          t=t.replace('Ar<El> a; void* p; u32 n; int id;','Ar<El> a; Mi m;' if y else 'Ar<El> a; Mt m;')
          mm='m.t.' if y else 'm.'
          t=t.replace('id = -1; fr(p, n); p = 0;','m.id = -1; fr(%sp, %sn); %sp = 0;'%(mm,mm,mm))
      elif y: t=t.replace('Ar<El> a; void* p;','char zz[0]; Ar<El> a; void* p;')
      F.setdefault('00b28360',[]).append((k+str(z)+str(y),t))
if __name__=='__main__': main()
