from k3 import *
import os
S=os.environ['S']; GV=open(S+'/inc/wkc2_gvector.h').read()
print('-----')
def hdr(buy,cp,x):
    m='''    Vec(const Vec& r) { if (buy(r.size())) { COPY } }
    void tidy() { if (f) { destroy(f, l); deallocate(f, e - f); } f = l = e = 0; }
    void xl() const __asm__("XL");
    BUY
    void insert_n('''
    bs={0:'bool buy(u32 n) { f = 0; l = 0; e = 0; if (n == 0) return false; else if (max_size() < n) xl(); else { f = allocate(n); l = f; e = f + n; } return true; }',
        1:'bool buy(u32 n) { f = 0; l = 0; e = 0; if (n == 0) return false; if (max_size() < n) xl(); else { T* q = allocate(n); f = q; l = q; e = q + n; } return true; }',
        2:'bool buy(u32 n) { f = l = e = 0; if (n == 0) return false; else if (max_size() < n) xl(); else { f = allocate(n); l = f; e = f + n; } return true; }',
        3:'bool buy(u32 n) { e = 0; f = 0; l = 0; if (n == 0) return false; else if (max_size() < n) xl(); else { f = allocate(n); l = f; e = f + n; } return true; }'}[buy]
    cs={0:'try { l = ucopy(r.f, r.l, f); } catch (...) { tidy(); throw; }',1:'l = ucopy(r.f, r.l, f);',2:'try { l = ucopy(It(r.f).p, It(r.l).p, f); } catch (...) { tidy(); throw; }',3:'try { l = uc2(r.f, r.l, f); } catch (...) { tidy(); throw; }',4:'try { l = uc3(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',5:'try { l = uc4(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',6:'try { l = uc5(r.f, r.l, f); } catch (...) { tidy(); throw; }',7:'try { l = uc6(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',8:'try { l = u8(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',9:'try { l = u9(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',10:'try { l = u10(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',11:'try { l = u11(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',12:'try { l = u12(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',13:'try { l = u13(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',14:'try { l = u14(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; }',15:'try { l = u15(It(r.f), r.l, f); } catch (...) { tidy(); throw; }'}[cp]
    return GV.replace('#ifndef WKC2_GVECTOR_H\n#define WKC2_GVECTOR_H\n','').replace('#endif\n\nPP','').replace('    void insert_n(',m.replace('COPY',cs).replace('BUY',bs).replace('XL',x),1).replace('    struct It {','    GV_AI static T* uc2(const T* a, const T* b, T* d) { return ucopy((T*)a, (T*)b, d); }\n    struct It {',1).replace('    static T* base(','''    GV_AI static T* uc3(It a, It b, T* d) { return ucopy(a.p, b.p, d); }
    GV_AI static T* uc4(It a, It b, T* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* uc5(const T* a, const T* b, T* d) { for (; a != b; ++d, ++a) construct(d, *a); return d; }
    GV_AI static T* uc6(It a, It b, T* d) { T* q = d; T* s = a.p; for (; s != b.p; ++s, ++q) construct(q, *s); return q; }
    static bool ne(const It& a, const It& b) { return a.p != b.p; }
    static bool en(const It& a, const It& b) { return b.p != a.p; }
    static bool eqq(const It& a, const It& b) { return b.p == a.p; }
    GV_AI static T* u8(It a, It b, T* d) { for (; b.p != a.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u9(It a, It b, T* d) { for (; ne(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u10(It a, It b, T* d) { for (; !eqq(b, a); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u11(It a, It b, T* d) { if (a.p != b.p) do { construct(d, *a.p); ++a.p; ++d; } while (b.p != a.p); return d; }
    GV_AI static T* u12(It a, It b, T* d) { while (a.p != b.p) { construct(d, *a.p); d++; a.p++; } return d; }
    GV_AI static T* u13(It a, It b, T* d) { for (; a.u != b.u; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u14(It a, const It& b, T* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u15(It a, T* b, T* d) { for (; a.p != b; ++a.p, ++d) construct(d, *a.p); return d; }
    static T* base(''',1)
import sys
PC='inline void* operator new(gv_size, void* p) throw() { return p; }'
V=[('00c334fc','fn_00c33108','struct E { u16 a, b; };','struct X { u16 k; Vec<E> v; IC };','k(o.k), v(o.v)'),
   ('00c36454','fn_00c3165c','struct E { u16 a, b; };','struct X { u32 a, b, c; Vec<E> v; IC };','a(o.a), b(o.b), c(o.c), v(o.v)')]
R={}
for a,xl,E,X,ini in V:
    fs=[]
    for b,c,ic,k,el in itertools.product((0,),(5,)+tuple(range(8,16)),(0,1),('new (p) X(o);','new ((void*)p) X(o);','new ((void*)(u32)p) X(o);','cn(p, o);'),(E,'struct E { u16 a[2]; };')):
        h=hdr(b,c,xl).rstrip()
        assert h.endswith('#endif'); h=h[:-6]
        fs.append(h+el+'\n'+X.replace('IC','X(const X& o) : %s { }'%ini if ic else '')+'\nstatic inline void cn(X* p, const X& o) { new (p) X(o); }\nextern "C" void fn_%s(X* p, const X& o) { %s }\n'%(a,k))
    r=go(a,fs,D=24,out=S+'/h_%s.cpp'%a); print(r[1]//16 if r else 0); print('\n'.join(r[4][:40]) if a>'00c35' else '')
