T1=open(__import__('os').environ['S']+'/u2/rk39.py').read(); exec(T1[:T1.index("F=[]")])
V=[];N=[]
E='if (fn_00b31d50(PP->m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } '
def add(b,t='const Sb* s',q='PK2Sb',m=''):
  V.append(s.replace('void dst()',m+' void dst()')+'static inline void z1(Sb* p) { fn_00b3227c(p); }\nstatic inline void z2(const Sb* p) { fn_00b3227c((void*)p); }\nstatic inline void z3(void* p) { fn_00b3227c(p); }\nstatic inline void z4(const void* p) { fn_00b3227c((void*)p); }\nvoid f(%s) { %s }\n// as ._Z1f%s 00b2f3c0\n'%(t,b,q)); N.append((t,b))
for t,q in (('const Sb* s','PK2Sb'),('Sb* s','P2Sb'),('volatile Sb* s','PV2Sb')):
 cv='((Sb*)s)'
 for pp in ('s','((Sb*)s)'):
  for z in ('z1((Sb*)s);','z2((const Sb*)s);','z3((void*)s);','z4((const void*)s);','fn_00b3227c((void*)s);','((Sb*)s)->kk();','((const Sb*)s)->k2();','if (s) z3((void*)s);','if (s) z2((const Sb*)s);'):
   for lk in ('g_m.lk(); BB g_m.ul();','{ const Mx* m = &g_m; ((Mx*)m)->lk(); BB ((Mx*)m)->ul(); }'):
    add(lk.replace('BB',E.replace('PP',pp)+z),t,q,'void kk() { fn_00b3227c(this); } void k2() const { fn_00b3227c((void*)this); }')
r=tryd.score('00b2f3c0',V,['-O3']); print(sorted([x[0] for x in r])[:30]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1000]); open(S+'/keep/qz_00b2f3c0.cpp','w').write(V[i])
