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
mk('00a6b6dc',perm('u32 t; DD int r = fn_00a59fdc(AA, &t, X1, X2, 0); if (r == 0) { r = -11; if (e) { if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; goto o; } } p->m_24 = r; o: g_y.f(AA, p, p, p + 0 ? (char*)p + 24 : 0, 1, 0); return 52;'.replace('p + 0 ? (char*)p + 24 : 0','(char*)p + 24'),{'DD':['Ob* d; Ob* e;','Ob* e; Ob* d;'],'X1, X2':['&d, &e']}))
mk('00a6b608',perm('Bf s; DD fn_00bc80a0(&s, 0, 84); fn_00a59fdc(AA, &s.m_4, &d, &e, 1); if (e) s.m_52 = e->m_148; g_y.f(AA, p, 0, 0, 1, &s); return 8;',{'DD':['Ob* d = 0; Ob* e = 0;','Ob* e = 0; Ob* d = 0;']}))
mk('00a6b7bc',perm('Bf s; DD fn_00bc80a0(&s, 0, 84); if (fn_00a59fdc(AA, &s.m_4, &d, &e, 1) != 0) return -1; s.m_40 = e->m_144; if (e->m_152 != 0) { s.m_52 = e->m_152; g_y.f(AA, p, 0, 0, 1, &s); } return 16;',{'DD':['Ob* d; Ob* e;','Ob* e; Ob* d;']}))
mk('00a6bc48',perm('if (p->m_24 != 5) { u32 t; DD fn_00a59fdc(AA, &t, &d, &e, 0); e->m_100 = p->m_28; if (e) e->m_148 = 0; } g_y.f(AA, p, p, (char*)p + 24, 1, 0); return 196;',{'DD':['Ob* d = 0; Ob* e = 0;','Ob* e = 0; Ob* d = 0;']}))
mk('00a6c53c',perm('if (p->m_24 == 0) { u32 t; DD fn_00a5a668(p->m_68); fn_00a59fdc(AA, &t, &d, &e, 0); e->m_100 = p->m_28; } g_y.f(AA, p, p, (char*)p + 24, 1, 0); return 196;',{'DD':['Ob* d = 0; Ob* e = 0;','Ob* e = 0; Ob* d = 0;']}))
mk('00a6be10',['struct { u32 a, b, c; u32 d[49]; } s; s.a = 2; s.b = 0; s.c = 0; fn_00bc8580(s.d, p, 196); g_y.f(AA, &s, s.d, s.d + 6, 1, 0); return 196;','struct { u32 a, b, c; u32 d[49]; } s = { 2 }; fn_00bc8580(s.d, p, 196); g_y.f(AA, &s, s.d, s.d + 6, 1, 0); return 196;','struct { u32 a, b, c; u32 d[49]; } s; s.c = 0; s.b = 0; s.a = 2; fn_00bc8580(s.d, p, 196); g_y.f(AA, &s, s.d, s.d + 6, 1, 0); return 196;'])
# writers
O=[]
for sz,rg in itertools.product(['u32 n','int n'],['Rg r; r.p = p; r.n = 28;','Rg r = { p, 28 };']):
    O.append('struct Rg { char* p; %s; };\nextern "C" int fn_00a4163c(int, void*);\nstatic int __attribute__((noinline)) stub_00a6e14c(int, Rg*) { __asm__ volatile ("" : : : "memory"); return 0; }\nvoid f(int o, char** q) { char* p = *q; %s stub_00a6e14c(o, &r); fn_00a4163c(o, p + 28); fn_00a4163c(o, p + 32); fn_00a4163c(o, p + 36); }\n// as ._Z1fiPPc 00a6e1b4\n'%(sz,rg))
go('00a6e1b4',O)
