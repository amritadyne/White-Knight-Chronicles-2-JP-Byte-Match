from dt98 import *
if __name__=='__main__':
  flags(HK)
  a='00c9194c'; it=[]
  D=['{ fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 1); }','{ void* m = tls_00bdd1b0_0.f_0; fn_00c8f930(m, p, ((RO*)p)->size, 1); }','{ RO* r = (RO*)p; fn_00c8f930(tls_00bdd1b0_0.f_0, r, r->size, 1); }','{ RO* r = (RO*)p; int n = r->size; fn_00c8f930(tls_00bdd1b0_0.f_0, p, n, 1); }','{ RO* r = (RO*)p; int n = r->size; void* m = tls_00bdd1b0_0.f_0; fn_00c8f930(m, p, n, 1); }']
  T2=TL.replace('struct tlsr { void* f_0; };','struct tlsr { void* f_0; };')
  for di,dd in enumerate(D):
   for tl in (TL,TL.replace('extern __thread tlsr tls_00bdd1b0_0','extern __thread void* tls_p').replace('struct tlsr { void* f_0; };\n','')):
    for m in ('m','e','mm'):
     for where in ('RO','D'):
      ro=RO; ro=ro[:ro.index(' void operator delete')]+(' void operator delete(void* p) '+dd if where=='RO' else '')+' };\n'
      t=hd(0,0)+tl+ro+MID[m][1]+CS('fn')+'struct D : '+MID[m][0]+' { int w[4]; Cs l; virtual ~D();'+('' if where=='RO' else ' void operator delete(void* p) '+dd)+' };\nD::~D() {}\n// as ._ZN1DD0Ev '+a+'\n'
      if 'tls_p' in tl: t=t.replace('tls_00bdd1b0_0.f_0','tls_p')
      it.append((f'{di}{"tls_p" in tl}{m}{where}',t))
  r=sweep(a,it,4); show(a,r[0][2],30)
  PUT=['if (f[4].n < lim) { FL* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22);','if (f[4].n >= lim) { fn_00c8e590(this, 4, p, 22); return; } FL* q = &f[4]; q->put(p);']
  FM='extern "C" { void fn_00c8e590(void*, int, void*, int); }\nstruct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };\nstruct Mem { char w[36]; int lim; FL f[8]; void put4(void* p) { @ } };\n'
  a='00e87ed8'; it=[]
  for pi,pp in enumerate(PUT):
   for bi,b in enumerate(('delete l; l = 0;','if (l) { delete l; } l = 0;','if (l) { delete l; l = 0; }','fr(l);','fr2(&l);','cl();','if (!l) return; delete l; l = 0;')):
    for m in ('m','e'):
     for vv in (0,1):
      C=CS('fn').replace('~Cs() {','void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() {')+'static inline void fr(Cs*& p) { delete p; p = 0; }\nstatic inline void fr2(Cs** p) { if (*p) { delete *p; } *p = 0; }\n'
      dc='virtual ~D() '+'{ '+b+' }' 
      cl='struct D : '+MID[m][0]+' { int w[2]; Cs* l; void cl() { delete l; l = 0; } virtual ~D(); };\nD::~D() { '+b+' }\n' if not vv else 'struct Dm : '+MID[m][0]+' { int w[2]; Cs* l; void cl() { delete l; l = 0; } virtual ~Dm() { '+b+' } };\nstruct D : Dm { virtual ~D(); };\nD::~D() {}\n'
      it.append((f'{pi}{bi}{m}{vv}',hd(2,0)+TL+FM.replace('@',pp)+RO.replace('CLS','34')+MID[m][1]+C+cl+'// as ._ZN1DD1Ev '+a+'\n'))
  r=sweep(a,it,4); show(a,r[0][2],40)
