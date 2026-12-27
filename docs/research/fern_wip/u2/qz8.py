src=open(__import__('os').environ['S']+'/u2/qz7.py').read(); exec(src[:src.index("V=[]\nL0=")].replace("go('00b26e04',V)",""))
L0='extern const char lbl_0120c1e8[];\n'
IN='''static inline u32* a1(u32* p, u32 i) { return p + i; }
static inline u32* a2(Rn* t, int d, u32 i) { return &t->m_1004[d][i]; }
struct Rq : Rn { u32* at(int d, u32 i) { return &m_1004[d][i]; } u32* a0(u32 i) { return &m_1004[m_1000][i]; } void sv(u32 i) { fn_00b78810(m_4, i, &m_1004[m_1000][i]); } };
struct S1 { u32 v[32]; }; struct Rs { u32 m_0; Dv* m_4; char z[992]; int m_1000; S1 s[8]; };
static inline void sv(Dv* d, u32 i, u32* o) { fn_00b78810(d, i, o); }
static inline void sr(Dv* d, u32 i, u32& o) { fn_00b78810(d, i, &o); }
'''
V=[];N=[]
AD=['(u32*)((char*)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)','(u32*)((u32)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)','&((Rn*)((u32*)t + (t->m_1000 * 32 + (u32)i)))->m_1004[0][0]','a1(t->m_1004[t->m_1000], i)','a1(t->m_1004[0], t->m_1000 * 32 + (u32)i)','a2(t, t->m_1000, i)','((Rq*)t)->at(t->m_1000, i)','((Rq*)t)->a0(i)','&((Rs*)t)->s[t->m_1000].v[i]']
for ad in AD:
 for c in ('fn_00b78810(d, (u32)i, %s);','sv(d, i, %s);','sr(d, i, *%s);'):
  for dd in ('Dv* d = t->m_4; ','Dv* d; d = t->m_4; '):
   for inc in ('if (++t->m_1000 > 16) ','t->m_1000 = t->m_1000 + 1; if (t->m_1000 > 16) '):
    V.append(h+IN+L0+'void f(Rn* t) { %sfor (u64 i = 0; i < 32; i++) %s %sfn_00c6b7a8(fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PushRenderState error: "), "stack over flow = "), "stack size("), 16), lbl_0120c1e8)); }\n// as ._Z1fP2Rn 00b59db8\n'%(dd,c%ad,inc)); N.append((ad,c))
go('00b59db8',V)
r,D=bat.score('00b59db8',V,fl=['-O2']); print(r)
s=open(S+'/best/00b26e04.cpp').read(); V=[]
i=s.index('void f(')
for ty in ('u8','u32','int'):
 for C in (('3','2','1'),):
  for w in ('KT n; switch (t->k) { case 5: n = 3; break; case 9: case 18: n = 2; break; case 12: case 17: n = 1; break; default: __asm__ volatile ("tw 31,1,1"); return; } fn_00b26bd0(y, n, p, x);','KT n; switch (t->k) { case 12: case 17: n = 1; break; case 9: case 18: n = 2; break; case 5: n = 3; break; default: __asm__ volatile ("tw 31,1,1"); return; } fn_00b26bd0(y, n, p, x);','switch (t->k) { case 12: case 17: fn_00b26bd0(y, 1, p, x); return; case 9: case 18: fn_00b26bd0(y, 2, p, x); return; case 5: fn_00b26bd0(y, 3, p, x); return; } __asm__ volatile ("tw 31,1,1");','switch (t->k) { case 17: case 12: fn_00b26bd0(y, 1, p, x); return; case 18: case 9: fn_00b26bd0(y, 2, p, x); return; case 5: fn_00b26bd0(y, 3, p, x); return; } __asm__ volatile ("tw 31,1,1");'):
   for pp in ('char* p = a + t->o; ',''):
    V.append(s[:i]+'void f(T* t, char* a, X* x, u32 y) { '+pp+w.replace('KT',ty).replace(', p,',', p,' if pp else ', a + t->o,')+' }\n// as ._Z1fP1TPcP1Xj 00b26e04\n')
r,D=bat.score('00b26e04',V,fl=['-O2']); print(r); go('00b26e04',V)
