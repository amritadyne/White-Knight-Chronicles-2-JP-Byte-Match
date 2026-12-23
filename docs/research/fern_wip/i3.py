import i2; from i2 import *
o=dict(F); F.clear()
for x in ('00aefa9c','00aefb8c'): F[x]=o[x]
for x,c in (('00b63f0c','fn_00b65624'),('00b63fa8','fn_00b658a4')):
    H='extern "C" void %s(void*, Rx*);\nstruct T { int z[9]; %s T(Rx* p) { %s(this, p); } };\n'%(c,NW,c)
    ad(x,'._Z1fPvRK2Op',H+'static inline T* mk(Rx* p) { return p ? new T(p) : 0; }\nT* f(void*, const Op& o) { return mk(o.p); }',H+'T* f(void*, const Op& o) { Rx* p = o.p; T* t = 0; if (p != 0) { t = new T(p); } return t; }',H+'T* f(void*, const Op& o) { Rx* p = o.p; T* t; if (!p) t = 0; else t = new T(p); return t; }',H+'T* f(void*, const Op& o) { Rx* p = o.p; T* t = 0; if (!p) goto out; t = new T(p); out: return t; }',H+'T* f(void*, const Op& o) { Rx* p = o.p; T* t = 0; while (p) { t = new T(p); break; } return t; }',H+'T* f(void*, const Op& o) { Rx* p = o.p; T* t = 0; if (__builtin_expect(p != 0, 0)) t = new T(p); return t; }',H+'T* f(void*, const Op& o) { Rx* p = o.p; T* t = 0; switch ((u32)p) { case 0: break; default: t = new T(p); } return t; }')
for x in ('00b6c434','00b6c528'):
    a=[s for l,s in o[x] if l=='131'][0]
    F[x]=[]
    for k,(d,i) in enumerate((('int y; Pn<int> a, b;','y(k)'),('int y; struct { int a, b, c, d; } v;','y(k) { v.a = 0; v.b = 0; v.c = 0; v.d = 0; }'),('int y; int a, b, c, d;','y(k), c(0), a(0), d(0), b(0)'),('int y; struct P { int a, b; P() : a(0), b(0) {} } p, q;','y(k)'),('int y; struct P { int a, b, c; P() : a(0), b(0), c(0) {} } p; int d;','y(k), d(0)'),('int y; int a, b; Bf c;','y(k), a(0), b(0)'),('int y; struct P { int a, c; P() { a = 0; c = 0; } } p, q;','y(k)'),('int y; Pn<int> a, b;','y(k)'))):
        t=a.replace('int y, a, b, c, d;',d).replace('y(k), a(0), b(0), c(0), d(0) {}',i+('' if '}' in i else ' {}'))
        F[x].append((str(k),t))
    F[x].append(('8',a.replace('y(k), a(0), b(0), c(0), d(0) {}','y(k) { a = 0; b = 0; c = 0; d = 0; }')))
    F[x].append(('9',a.replace('y(k), a(0), b(0), c(0), d(0) {}','y(k) { b = 0; d = 0; a = 0; c = 0; }')))
    F[x].append(('10',a.replace('y(k), a(0), b(0), c(0), d(0) {}','y(k) { c = 0; a = 0; d = 0; b = 0; }')))
s=o['00b58788'][0][1]
F['00b58788']=[(str(k),f(s)) for k,f in enumerate((lambda s:s.replace('T* t, int k','T* t, u8 k').replace('._Z1fP1Ti','._Z1fP1Th'),lambda s:s.replace('t->h[k] = o;','Op* h = t->h; h[k] = o;'),lambda s:s.replace('struct T {','struct T { void f(int k, const Op& o);').replace('void f(T* t, int k, const Op& o)','void T::f(int k, const Op& o)').replace('t->','').replace('G* g = g;','G* g = this->g;').replace('._Z1fP1Ti','._ZN1T1fEi'),lambda s:s.replace('G* g; int y[2];','int gg; int y[2];').replace('G* g = t->g;','G* g = (G*)t->gg;')))]
if __name__=='__main__': main()
