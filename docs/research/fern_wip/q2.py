import fam; from fam import *
F.clear()
RD='''struct Rd { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(); virtual int v17(); };
'''
H=RD+'extern "C" void fn_00c701d4(void*, Bf*);\nstruct T { char x[16]; int l; };\n'
L={'a':'r->en(); while (r->nx(0)) { if (r->kd() == 31) { BODY } } r->lv();','b':'r->en(); for (; r->nx(0); ) { if (r->kd() != 31) continue; BODY } r->lv();','c':'r->en(); while (r->nx(0)) { switch (r->kd()) { case 31: { BODY break; } } } r->lv();'}
B={'0':'fn_00c701d4(&t->l, &Bf(r->st()));','1':'Bf b(r->st()); fn_00c701d4(&t->l, &b);','2':'const char* s = r->st(); Bf b(s); fn_00c701d4(&t->l, &b);'}
D={'0':'char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0;','1':'if (p && n) fn_00b2e380(p, n); n = 0; p = 0;','2':'if (p && n) fn_00b2e380(p, n); p = 0; n = 0;'}
for l in L:
  for b in B:
    for d in D:
     for sg,(a,c) in enumerate((('int, ','iP2RdP1T'),('Rd& r_, ',''))):
      if sg: continue
      F.setdefault('00b17b78',[]).append((l+b+d,W+PF.replace(D['0'],D[d])+H+'void f(int, Rd* r, T* t) { %s }\n// as ._Z1fiP2RdP1T 00b17b78\n'%L[l].replace('BODY',B[b]).replace('&Bf(r->st())','ad(Bf(r->st()))').replace('BODY','')))
      F['00b17b78'][-1]=(F['00b17b78'][-1][0],F['00b17b78'][-1][1].replace('struct T {','static inline Bf* ad(const Bf& b) { return (Bf*)&b; }\nstruct T {'))
# 00b1909c
H2='''struct SV { SV(); virtual ~SV(); };
'''
if __name__=='__main__': main()
