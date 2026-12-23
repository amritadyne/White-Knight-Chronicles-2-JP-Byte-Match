from dt100 import *
from dt103 import L
if __name__=='__main__':
  flags(HK)
  M='extern "C" { void fn_00c8e590(void*, int, void*, int); void fn_00c8f930(void*, void*, int, int); void fn_00cb6928(void*); }\nstruct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };\nstruct Mem { char w[36]; int lim; FL f[16]; void put(void* p, int i, int c) { if (f[i].n < lim) { FL* q = &f[i]; q->put(p); } else fn_00c8e590(this, i, p, c); } };\n#define TM ((Mem*)tls_00bdd1b0_0.f_0)\n'
  M=M.replace('#define TM ((Mem*)tls_00bdd1b0_0.f_0)\n','')
  AR=['template <int Z> struct Ar { void* d; int n; int cap; ~Ar() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * Z, 24); } };\n']
  LP=['for (int i = 0; i < n; i++) d[i].~Ar();','int k = n; for (int i = 0; i < k; i++) d[i].~Ar();','int k = n; Ar<4>* p = d; for (int i = 0; i < k; i++) p[i].~Ar();']
  for a in ('00cac4c0','00cab5f0'):
   it=[]
   for li,lp in enumerate(LP):
    for qi,q in enumerate(('delete q;','if (q) delete q;')):
     for ai,al in enumerate(('if (own) { for (int i = 0; i < n200; i++) delete a[i]; }','if (own) { for (int i = 0; i < n200; i++) { It* x = a[i]; if (x) delete x; } }')):
      for ei,en in enumerate(('if (n) fn_00c8f930(tls_00bdd1b0_0.f_0, d, n * 128, 24);','if (n != 0) { int s = n * 128; fn_00c8f930(tls_00bdd1b0_0.f_0, d, s, 24); }')):
       c='struct Ed { void* d; int n; int z[3]; ~Ed() { '+en+' } };\nstruct Q { int w[18]; Ed e[22]; void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put(p, 11, 4); } };\nstruct It { int w; ~It() { fn_00cb6928(this); } void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put(p, 1, 1); } };\nstruct AA { Ar<4>* d; int n; int cap; ~AA() { '+lp+' if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 12, 24); } };\nstruct T : Cs { Q* q; int z60[17]; AA aa; int z140; u8 own; It* a[13]; int n200; int z204[124]; Ar<12> b; ~T(); };\nT::~T() { '+q+' '+al+' }\n'
       it.append((f'{li}{qi}{ai}{ei}',hd(0,0)+TL+M+'extern HkLock g_list;\ntypedef HkSection<&g_list> Cs;\n'+AR[0]+c+'// as ._ZN1TD1Ev '+a+'\n'))
   r=sweep(a,it,3); show(a,r[0][2],60)
