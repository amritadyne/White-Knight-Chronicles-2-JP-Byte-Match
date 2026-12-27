import os,re
t=open(os.environ['S']+'/u2/c3.py').read(); exec(t[:t.index("t=open(os.environ['S']+'/u2/c2.py').read()\nt=t[t.index")])
def mk2(a,bodies):
    O=[]
    for b in bodies:
        O.append(H+'int f(void* a, int b, int c, Rq* p) { %s }\n// as ._Z1fPviiP2Rq %s\n'%(b,a))
        O.append(H+'int f(void* a, int b, int c, void* v) { Rq* p = (Rq*)v; %s }\n// as ._Z1fPviiPv %s\n'%(b.replace('g_y.f(a, p, p, (char*)p + 24','g_y.f(a, v, v, (char*)v + 24'),a))
        O.append(H+'static inline void rp(void* a, Rq* p) { g_y.f(a, p, p, (char*)p + 24, 1, 0); }\nint f(void* a, int b, int c, Rq* p) { %s }\n// as ._Z1fPviiP2Rq %s\n'%(b.replace('g_y.f(a, p, p, (char*)p + 24, 1, 0)','rp(a, p)'),a))
        O.append(H+'static inline void rp(void* a, void* p) { g_y.f(a, p, p, &((Rq*)p)->m_24, 1, 0); }\nint f(void* a, int b, int c, Rq* p) { %s }\n// as ._Z1fPviiP2Rq %s\n'%(b.replace('g_y.f(a, p, p, (char*)p + 24, 1, 0)','rp(a, p)'),a))
    go(a,O)
O=[]
for b in ['if (p->m_24 == 0) { int r = fn_00a59fdc(a, t, &d, &e, 1); if (r == 0) { r = -11; if (e) { *(char*)e = 0; e->m_20 &= 0x7fffffff; goto o; } } p->m_24 = r; } o:',
          'if (p->m_24 == 0) { int r = fn_00a59fdc(a, t, &d, &e, 1); if (r == 0) { if (e != 0) { *(char*)e = r; e->m_20 &= 0x7fffffff; } else p->m_24 = -11; } else p->m_24 = r; }',
          'if (p->m_24 == 0) { int r = fn_00a59fdc(a, t, &d, &e, 1); if (r != 0) p->m_24 = r; else if (e == 0) p->m_24 = -11; else { *(char*)e = r; e->m_20 &= 0x7fffffff; } }']:
  for dd in ['Ob* e = 0; Ob* d; u32 t[10];','Ob* e = 0; Ob* d; u32 t[9];']: O.append(dd+' '+b+' g_y.f(a, p, p, (char*)p + 24, 1, 0); return 28;')
mk2('00a6bd20',O)
O=[]
for cp in ['*(By17*)e = *(By17*)&p->m_28;','*(By17*)e = *(const By17*)((char*)p + 28);','char* w = (char*)e; const char* v = (char*)&p->m_28; w[0] = v[0]; w[1] = v[1]; w[2] = v[2]; w[3] = v[3]; *(By13*)(w+4) = *(By13*)(v+4);']:
    dd='Ob* e; Ob* d; u32 t[10];'
    O.append(dd+' if (p->m_24 == 0) { if (fn_00a59fdc(a, t, &d, &e, 0) != 0 || e == 0) return -1; '+cp+' } g_y.f(a, p, p, (char*)p + 24, 1, 0); return 48;')
    O.append(dd+' int r = 48; if (p->m_24 == 0) { r = -1; if (fn_00a59fdc(a, t, &d, &e, 0) != 0 || e == 0) goto o; '+cp+' } g_y.f(a, p, p, (char*)p + 24, 1, 0); r = 48; o: return r;')
H=H0.replace("struct By17","struct By13 { char c[13]; }; struct By17")
mk2('00a6beac',O)
