import os,re
t=open(os.environ['S']+'/u2/c4.py').read(); exec(t[:t.index("O=[]\nfor b in")])
H=H0.replace("struct By17","struct Rs { u32 z0[6]; int m_24; char s[17]; }; struct By17")
O=[]
for dd in ['Ob* e; Ob* d; u32 t[10];','Ob* e; Ob* d; u32 t[14];']:
  for cp in ['__builtin_memcpy(e, ((Rs*)p)->s, 17);','fn_00bc8580(e, ((Rs*)p)->s, 17);'][:1]:
    O.append(dd+' if (p->m_24 == 0) { if (fn_00a59fdc(a, t, &d, &e, 0) != 0 || e == 0) return -1; '+cp+' } g_y.f(a, p, p, (char*)p + 24, 1, 0); return 48;')
    O.append(dd+' int r = -1; if (p->m_24 != 0 || (fn_00a59fdc(a, t, &d, &e, 0) == 0 && e != 0)) { if (p->m_24 == 0) '+cp+' g_y.f(a, p, p, (char*)p + 24, 1, 0); r = 48; } return r;')
    O.append(dd+' int r; if (p->m_24 == 0) { r = fn_00a59fdc(a, t, &d, &e, 0); if (r != 0) return -1; if (e == 0) return -1; '+cp+' } g_y.f(a, p, p, (char*)p + 24, 1, 0); return 48;')
    O.append(dd+' int r = 48; if (p->m_24 == 0) { r = -1; if (fn_00a59fdc(a, t, &d, &e, 0) != 0 || e == 0) goto o; '+cp+' } g_y.f(a, p, p, (char*)p + 24, 1, 0); r = 48; o: return r;')
mk2('00a6beac',O)
H=H0
O=[]
for b in ['if (p->m_24 == 0) { int r = fn_00a59fdc(a, t, &d, &e, 1); int z = r; if (r == 0) { r = -11; if (e) { *(char*)e = z; e->m_20 &= 0x7fffffff; goto o; } } p->m_24 = r; } o:',
 'if (p->m_24 == 0) { int z = fn_00a59fdc(a, t, &d, &e, 1); int r = z; if (z == 0) { r = -11; if (e) { *(char*)e = z; e->m_20 &= 0x7fffffff; goto o; } } p->m_24 = r; } o:',
 'if (p->m_24 == 0) { int r = fn_00a59fdc(a, t, &d, &e, 1); if (r == 0 && e == 0) r = -11; if (r) p->m_24 = r; else { *(char*)e = 0; e->m_20 &= 0x7fffffff; } }',
 'if (p->m_24 == 0) { int r = fn_00a59fdc(a, t, &d, &e, 1); int q = r; if (q == 0) { if (e == 0) q = -11; else { *(char*)e = r; e->m_20 &= 0x7fffffff; } } if (q) p->m_24 = q; }',
 'if (p->m_24 == 0) { int r = fn_00a59fdc(a, t, &d, &e, 1); if (r == 0) r = e ? 0 : -11; if (r) p->m_24 = r; else { *(char*)e = 0; e->m_20 &= 0x7fffffff; } }']:
  O.append('Ob* e = 0; Ob* d; u32 t[10]; '+b+' g_y.f(a, p, p, (char*)p + 24, 1, 0); return 28;')
mk2('00a6bd20',O)
H=H.replace("struct Tf { u32 z[14];","struct Fa { u32 (*f)(const void*); }; struct Fb { int (*f)(void*, u32, void*, u32**); };\nstruct Tf { u32 z0[4]; const Fb* m_16; u32 z[9];").replace("const void*); };","const void*); const Fa* m_60; };")
t=open(os.environ['S']+'/u2/c3.py').read()
exec(t[t.index('def fn(o'):t.index("mk1('00a6c614'")])
def fn2(x):
    O=[]
    for o in fn(0,0,x):
        o=re.sub(r'\(\(u32\*\)p\)\[(\d+)\]',r'((u32*)p)[\1]',o)
        O.append(H+'static inline void rp(void* a, Rq* p, int k) { g_y.f(a, p, p, (char*)p + 24, k, 0); }\nstruct Pv { u32 z[%d]; int m_0; u32 m_4; };\nint f(void* a, int b, int c, Rq* p) { %s }\n// as ._Z1fPviiP2Rq %s\n'%(6+x//4,re.sub(r'g_y.f\(a, p, p, \(char\*\)p \+ 24, (\d), 0\)',r'rp(a, p, \1)',o),'00a6c614' if x else '00a6c860'))
        O.append(H+'static inline int pre(Rq* p) { if (p->m_24 == 0) { void* w = (char*)p + %d; if (fn_00a2c72c(w) != 0) p->m_24 = -987; fn_00a5a668(w); } }\nstatic inline int go(void* a, Rq* p) { %s }\nint f(void* a, int b, int c, Rq* p) { pre(p); return go(a, p); }\n// as ._Z1fPviiP2Rq %s\n'%(68+x,re.sub(r'if \(p->m_24 == 0\) \{.*?\} fn_00a59','fn_00a59',o),'00a6c614' if x else '00a6c860'))
    return O
go('00a6c614',fn2(32)); go('00a6c860',fn2(0))
