import os,bat,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
H='''struct Ob { u32 z0[5]; u32 m_20; u32 z1[11]; u32 m_68; u32 z2[7]; u32 m_100; u32 z3[10]; u32 m_144; u32 m_148, m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; u32 y[9]; char m_68[4]; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
extern const Tf g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void fn_00a5a668(void*); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Bf { u32 m_0, m_4, y[8]; u32 m_40, m_44, m_48, m_52, x[7]; };
'''
def mk(a,bodies,sig=None):
    O=[]
    for b in bodies:
        for at,m in (('void*','Pv'),('u32','j'),('int','i')):
            A='a' if at=='void*' else '(void*)a'
            O.append(H+'int f(%s a, int b, int c, Rq* p) { %s }\n// as ._Z1f%siiP2Rq %s\n'%(at,b.replace('AA',A),m,a))
    go(a,O)
def perm(b,opts):
    r=[b]
    for k,vs in opts.items(): r=[x.replace(k,v) for x in r for v in vs]
    return r

T={'TT':['u32 t[10];'],'DD':['Ob* d; Ob* e;','Ob* e; Ob* d;'],'NN':['Ob* d = 0; Ob* e = 0;','Ob* e = 0; Ob* d = 0;']}
mk('00a6b6dc',perm('TT DD int r = fn_00a59fdc(AA, t, &d, &e, 0); if (r == 0) { r = -11; if (e) { if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; goto o; } } p->m_24 = r; o: g_y.f(AA, p, p, (char*)p + 24, 1, 0); return 52;',T)
 +perm('TT DD int r = fn_00a59fdc(AA, t, &d, &e, 0); if (r == 0 && e == 0) r = -11; if (r != 0) p->m_24 = r; else if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; g_y.f(AA, p, p, (char*)p + 24, 1, 0); return 52;',T))
mk('00a6b7bc',perm('Bf s; DD int r = -1; fn_00bc80a0(&s, 0, 84); if (fn_00a59fdc(AA, &s.m_4, &d, &e, 1) == 0) { s.m_40 = e->m_144; if (e->m_152 != 0) { s.m_52 = e->m_152; g_y.f(AA, p, 0, 0, 1, &s); } r = 16; } return r;',T)
 +perm('Bf s; DD fn_00bc80a0(&s, 0, 84); int r = -1; if (fn_00a59fdc(AA, &s.m_4, &d, &e, 1) == 0) { s.m_40 = e->m_144; r = 16; if (e->m_152 != 0) { s.m_52 = e->m_152; g_y.f(AA, p, 0, 0, 1, &s); } } return r;',T))
mk('00a6bc48',perm('if (p->m_24 != 5) { TT NN fn_00a59fdc(AA, t, &d, &e, 0); e->m_100 = p->m_28; if (e) e->m_148 = 0; } g_y.f(AA, p, p, (char*)p + 24, 1, 0); return 196;',T)+perm('TT NN if (p->m_24 != 5) { fn_00a59fdc(AA, t, &d, &e, 0); e->m_100 = p->m_28; if (e) e->m_148 = 0; } g_y.f(AA, p, p, (char*)p + 24, 1, 0); return 196;',T))
mk('00a6c53c',perm('if (p->m_24 == 0) { TT NN fn_00a5a668(p->m_68); fn_00a59fdc(AA, t, &d, &e, 0); e->m_100 = p->m_28; } g_y.f(AA, p, p, (char*)p + 24, 1, 0); return 196;',T))
