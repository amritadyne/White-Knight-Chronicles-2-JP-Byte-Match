import ch10; from ch10 import *
o10=dict(C); C.clear()
t=[s for l,s in o10['00b5159c'] if l=='r2int, 0'][0]
i=t.index('void rs('); j=t.index('void cp(')
C['00b5159c']=[(str(k),t[:i]+b+' '+t[j:]) for k,b in enumerate((
'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); n = m; p = 0; if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); }',
'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = m; if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); }',
'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); else p = 0; n = m; }',
'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }',
'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; p = q; } }'))]
C['00b5159c']+=[(l+'x',s.replace('Pn() : p(0), n(0)','Pn() : n(0), p(0)').replace('u32 m) : p(0), n(0)','u32 m) : n(0), p(0)')) for l,s in C['00b5159c']]
P2=P[:P.index('template <class T> struct Pn')]+'''template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} Pn(u32 m) : p(0), n(0) { rs(m); } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } ~Pn() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } T& operator[](int i) { return p[i]; } };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
'''
def ad2(xs,sym,*b):
    for x in xs.split(): C.setdefault(x,[]).extend(('%d'%(i+len(C.get(x,[]))),W+P2+t+'\n// as %s %s\n'%(sym,x)) for i,t in enumerate(b))
# b653c0: mesh ctor
H='''struct V4 { float x, y, z, w; };
struct M3 { V4 a, b, c; };
struct Nd { char z[%d]; %s v; };
struct Tb { int z[5]; u32 n; Nd** v; };
extern "C" void fn_00b2df78(void*);
struct L0 : stub_C { virtual ~L0() {} };
struct L1 : L0 { int z; Bf b; virtual ~L1() {} };
struct T : L1 { Pn<%s> a, c; Op h; T(Tb* t); virtual ~T(); };
'''
for x,off,ty in (('00b653c0',40,'V4'),('00b65b20',40,'V4'),('00b658a4',16,'M3'),('00b65624',16,'M3')):
    h=H%(off,ty,ty)
    h=h.replace('struct L0 : stub_C { virtual ~L0() {} };\n','').replace('L1 : L0','L1 : stub_C')
    for j,b in enumerate(('T::T(Tb* t) : a(t->n), h((Rx*)t) { for (u32 i = 0; i < t->n; i++) a[i] = t->v[i]->v; }','T::T(Tb* t) : a(t->n), c(), h((Rx*)t) { for (u32 i = 0; i < t->n; i++) a.p[i] = t->v[i]->v; }','T::T(Tb* t) : a(t->n), h((Rx*)t) { u32 n = t->n; for (u32 i = 0; i < n; i++) a[i] = t->v[i]->v; }')):
        ad2(x,'._ZN1TC1EP2Tb',h+b)
        ad2(x,'._ZN1TC1EP2Tb',h.replace('struct L1 : stub_C','struct L0 : stub_C { virtual ~L0() {} };\nstruct L1 : L0')+b)
        ad2(x,'._ZN1TC1EP2Tb',h.replace('struct T : L1','struct L2 : L1 { virtual ~L2() {} };\nstruct T : L2')+b)
# b24f4c
for x in ('00b24f4c','00b25138'):
    h='struct Tb { int z[5]; u32 n; };\nextern "C" void* fn_00bc8580(void*, void*, u32);\nstruct L1 : stub_C { virtual ~L1() {} };\nstruct T : L1 { int z; Op h; Ar<void> a; T(const Op& o); virtual ~T(); };\n'
    R='void rv(u32 m) { T** q = (T**)fn_00b2e4dc(m * 4, 16); fn_00bc8580(q, d, n * 4); if (d) fn_00b2e380(d, cap * 4); d = q; cap = m; } '
    b='T::T(const Op& o) : h(o) { a.rv(((Tb*)o.p)->n); }'
    z=(W+P2).replace('Ar() : cap(0)',R+'Ar() : cap(0)').replace('template <class T> struct Ar','extern "C" void* fn_00bc8580(void*, void*, u32);\ntemplate <class T> struct Ar')
    for j,(q1,q2) in enumerate((('',''),('d = q; cap = m;','cap = m; d = q;'))): C.setdefault(x,[]).append((str(j),z.replace(q1,q2) if q1 else z)); C[x][-1]=(str(j),C[x][-1][1]+h+b+'\n// as ._ZN1TC1ERK2Op %s\n'%x)
if __name__=='__main__':
    run({k:v for k,v in C.items() if len(sys.argv)<2 or k in sys.argv[1:]},60)
