import bat,os,itertools
S=os.environ['S']
s=open(S+'/keep/hj_00b5de60.cpp').read()
K0='u32 c = l->m_4; char* o8 = (char*)t + l->m_8; Sg* s = (Sg*)(o8 + t->m_16);'; assert K0 in s
X=['u32 c = l->m_4; Sg* s = (Sg*)EE;','Sg* s = (Sg*)EE; u32 c = l->m_4;','u32 c = l->m_4; u32 o = l->m_8; Sg* s = (Sg*)EE2;','u32 c = l->m_4; u32 b = t->m_16; Sg* s = (Sg*)EE;','u32 c = l->m_4; u32 o = l->m_8; u32 b = t->m_16; Sg* s = (Sg*)EE2;']
H='''static inline char* f1(const Tm* t, u32 i) { u32 a = (u32)t + i; return (char*)(a + t->m_16); }
static inline char* f2(const Tm* t, u32 i) { u32 a = i + (u32)t; return (char*)(a + t->m_16); }
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const Tm* t, const u32& i) { return (char*)t + i + t->m_16; }
static inline char* f5(const Tm* t, u32 i) { char* a = (char*)t; a += i; a += t->m_16; return a; }
static inline char* f6(const Tm* t, u32 i) { u32 a = (u32)t; a += i; a += t->m_16; return (char*)a; }
static inline char* f7(const Tm* t, int i) { return (char*)t + i + t->m_16; }
static inline char* f8(const Tm* t, Li* l) { return (char*)t + l->m_8 + t->m_16; }
static inline char* f9(Li* l, const Tm* t) { char* a = (char*)t + l->m_8; return a + t->m_16; }
static inline char* fa(const void* t, u32 i) { return (char*)t + i; }
'''
E=['f1(t, l->m_8)','f2(t, l->m_8)','f3(t, l->m_8, t->m_16)','f4(t, l->m_8)','f5(t, l->m_8)','f6(t, l->m_8)','f7(t, l->m_8)','f8(t, l)','f9(l, t)','(fa(t, l->m_8) + t->m_16)','fa(fa(t, l->m_8), t->m_16)','((char*)t + (l->m_8 + t->m_16))','(((char*)t + t->m_16) + l->m_8)','((u32)t + l->m_8 + t->m_16)','(l->m_8 + (u32)t + t->m_16)','((char*)t + (int)l->m_8 + t->m_16)','((char*)t + (int)l->m_8 + (int)t->m_16)','&((char*)t)[l->m_8] + t->m_16']
V=[]
for lt in ('u32 m_0, m_4, m_8;','u32 m_0, m_4; int m_8;','u32 m_0; int m_4, m_8;'):
 for x in X:
  for e in E:
   e2=e.replace('l->m_8','o')
   if 'EE2' in x and e2==e: continue
   V.append(s.replace(K0,x.replace('EE2',e2).replace('EE',e)).replace('u32 m_0, m_4, m_8;',lt).replace('static inline void bt',H+'static inline void bt',1))
r,D=bat.score('00b5de60',V,fl=['-O2']); k=r.index(min(r)); print(sorted(r)[:8]); bat.show('00b5de60',D[k],900) if r[k] else 0
if r[k]<2: open(S+('/keep/hj_00b5de60.cpp' if r[k] else '/gm/u2_00b5de60.cpp'),'w').write(V[k]); print(V[k][V[k].index('u32 f('):])
# 00b5dd18 from the same shape
base=V[k]; O=[]
B0='bt(m, a->k);'
for sw in ('switch (a->k) { case 5: m |= 1; break; case 7: m |= 2; break; case 9: m |= 4; break; case 11: m |= 8; break; }','switch (a->k) { case 7: m |= 2; break; case 5: m |= 1; break; case 9: m |= 4; break; case 11: m |= 8; break; }','if (a->k == 7) m |= 2; else if (a->k == 5) m |= 1; else if (a->k == 9) m |= 4; else if (a->k == 11) m |= 8;'):
 for n in ('u32 n','u16 n','int n'):
  for lt in ('u32 r = 0; u32 c = l->m_4;','u32 c = l->m_4; u32 r = 0;'):
   O.append(base.replace(B0,sw).replace('u16 n =',n+' =').replace('00b5de60','00b5dd18').replace('u32 r = 0; u32 c = l->m_4;',lt))
r,D=bat.score('00b5dd18',O,fl=['-O2']); k=r.index(min(r)); print(r); bat.show('00b5dd18',D[k],900) if r[k] else 0
open(S+('/keep/hj_00b5dd18.cpp' if r[k] else '/gm/u2_00b5dd18.cpp'),'w').write(O[k])
