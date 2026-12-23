import j4; from j4 import *
o=dict(F); F.clear()
x='00b5a74c'
for l,s in o[x][:3]:
    for i,(a,b) in enumerate((('fn_00b7e84c(gv, &t->a, y, q','void** pp = &t->a; fn_00b7e84c(gv, pp, y, q'),('fn_00b7e84c(gv,','void* g = gv; fn_00b7e84c(g,'),('K2 q; switch','int kk = k; K2 q; switch'),('u8 m = ','int m = '),('u8)','u32)'),('T* t = new T; u8 m = s ? s[3] : 0; K2 q;','T* t = new T; K2 q; u8 m = s ? s[3] : 0;'),('extern void* gv;','extern int* gv;'),('extern void* gv;','extern struct GG* gv;'),('fn_00b7e84c(void*, void**','fn_00b7e84c(u32, void**'))):
        t=s.replace(a,b)
        if i==8: t=t.replace('extern void* gv;','extern u32 gv;')
        if t!=s: F.setdefault(x,[]).append((l+'_%d'%i,t))
MM='struct T;\nextern "C" void fn_00aee590(T*, Rx*);\nstruct T { int z; Rx* r; int y[6]; u32 m; u32 c; int x; bool b; };\n'
LO='sc3(t->m, 104); sc4(t->m, 0, 102); t->b = true; sc3(t->c, 108); sc3(t->m, 104); }'
ad('00aee648','._Z1fP1T',*[SC+MM+'void f(T* t) { '+b+LO for b in ('{ Op o(t->r); fn_00aee590(t, o.p); } ','Rx* p = t->r; { Op o(p); fn_00aee590(t, p); } ')],*[SC.replace('u64 p1 __asm__("3") = a','u64 p1 __asm__("3") = (u32)a')+MM+'void f(T* t) { { Op o(t->r); fn_00aee590(t, o.p); } '+LO])
for x in ('00b33b98','00b33c7c'):
    s=o[x][0][1]
    F[x]=[('0',s.replace('struct T { Pl a;','struct T : Pl {')),('1',s.replace('struct T { Pl a;','struct T { int z0; void* p; int y0[2]; bool own; u32 n; ~T() { if (own) fn_00b2e380(p, n); }'))]
s=o['00b31514'][0][1]
x='00b31514'
F[x]=[('0',s.replace('u32 h; Pn<Q8> a[2];','u32 h; struct Pp { Pn<Q8> a, b; } v;')),('1',s.replace('struct T { u32 h; Pn<Q8> a[2];','struct H { u32 h; };\nstruct T : H { Pn<Q8> a[2];')),('2',s.replace('u32 h; Pn<Q8> a[2];','u32 h; struct Pp { Pn<Q8> a[2]; } v;'))]
for l,s in o['00af875c']:
    F.setdefault('00af875c',[]).append((l,re.sub(r'\brs\b(?=\(u32 m\) \{ if \(m )','rz',s,1).replace('a.rs(','a.rz(')))
B=('u32 m = o.p->n; if (s < m) { if (!n) n = m - s; u32 e = n + s; if (m >= e) { %s return; } } TR;','if (s < o.p->n) { if (!n) n = o.p->n - s; if (n + s <= o.p->n) { u32 e = n + s; %s return; } } TR;','u32 m = o.p->n; if (s < m) { u32 e; if (n) e = n + s; else { n = m - s; e = n + s; } if (e <= m) { %s return; } } TR;','u32 m = o.p->n; if (s < m) { if (n == 0) n = m - s; if (n + s <= m) { u32 e = n + s; %s return; } } TR;')
for k,b in enumerate(B):
  for j,bb in enumerate(('h = o; b = s; c = e; d = h.p->n; a = s;','h = o; b = s; c = e; d = b; a = s;','h = o; a = s; b = s; c = e; d = b;')):
   for q,LL in enumerate((LK,LK.replace('Hp& operator=(const Hp& o) { if (&o != this) { rel(); p = o.p; if (p) p->ar(); } return *this; }','Hp& operator=(const Hp& o) { if (this != &o) { rel(); set(o.p); } return *this; } void set(Hx* q) { p = q; if (p) p->ar(); }'))):
    ad('00b2f5a8','._ZN1T1fERK2Hpjj',LL%'void f(const Hp& o, u32 s, u32 n);'+'void T::f(const Hp& o, u32 s, u32 n) { '+b%bb+' }')
    ad('00b2f978','._ZN1TC1ERK2Hpjj',LL%'T(const Hp& o, u32 s, u32 n);'+'T::T(const Hp& o, u32 s, u32 n) { '+b%bb+' }')
if __name__=='__main__': main()
