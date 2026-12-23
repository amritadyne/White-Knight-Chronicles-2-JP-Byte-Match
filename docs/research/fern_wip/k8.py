import k7; from k7 import *
import re
o=dict(F); o6=dict(k7.o) ; F.clear()
s=o['00b585a0'][2][1]
x='00b585a0'
for i,(a,b) in enumerate((('int i, void* p) { Q* q = t->q; sw(q, i, p);','int i, void* p) { sw(t->q, i, p);'),('void f(T* t, int i, void* p)','void f(T* t, u32 i, void* p)'),('Q* q = t->q; sw','T& r = *t; Q* q = r.q; sw'),('t->h[i] =','(t->h + i)[0] ='),('void f(T* t, int i, void* p) { Q* q = t->q;','void f(T* t, int i, void* p) { int j = i; Q* q = t->q;'),('IT','IT'),('static inline void sw(Q* q, int i','static inline void sw(Q* q, u32 i'),('static inline void sw(Q* q, int i','static inline void sw(Q* q, const int& i'),('static inline void sw(Q* q, int i','static inline void sw(Q* q, u8 i'))):
    t=s.replace(a,b)
    if i==0: t=t.replace('fn_00b8313c(q->p','fn_00b8313c(t->q->p')
    if i==1: t=t.replace('1TiPv','1TjPv')
    if t!=s: F.setdefault(x,[]).append((str(i),t))
    # member function form
F[x].append(('m',s.replace('Op h[4]; Op k; };','Op h[4]; Op k; void f(int i, void* p); };').replace('void f(T* t, int i, void* p) {','void T::f(int i, void* p) { T* t = this;').replace('._Z1fP1TiPv','._ZN1T1fEiPv')))
F[x].append(('en','enum KE { ka, kb = 0x7fffffff };\n'+s.replace('void f(T* t, int i','void f(T* t, KE i').replace('1TiPv','1T2KEPv')))
F['00b645f8']=[]
for l,s in o6['00b645f8']:
    F['00b645f8'].append((l+'a',s.replace('a.p->s','a.p->s').replace('const char* s0 = o.p->s;','Rx* r = o.p; const char* s0 = r->s;').replace('Op(o)','Op(o.p)')))
    F['00b645f8'].append((l+'b',s.replace('T* t = new T;','const Op* oo = &o; T* t = new T;').replace('o.p->s','oo->p->s').replace('Op(o)','Op(*oo)')))
    F['00b645f8'].append((l+'c',re.sub(r't->m\.a = v0.*?v3;|M4\d? .*?v3;( t->m = m4;)?','t->m.sid();',s).replace('struct M4 { V a, b, c, d; };','extern "C" { extern const float v0[], v1[], v2[], v3[]; }\nstruct M4 { V a, b, c, d; void sid() { a = vec_ld(0, v0); b = vec_ld(0, v1); c = vec_ld(0, v2); d = vec_ld(0, v3); } };').replace('extern V v0, v1, v2, v3;','')))
if __name__=='__main__': main()
