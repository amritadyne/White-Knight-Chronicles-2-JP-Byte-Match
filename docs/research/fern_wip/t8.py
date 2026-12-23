import t7; from t7 import *
c=dict(F['00b19ab0'])['a'];d=dict(F['00b19ab0'])['c']; o16=dict(F['00b16784'])['0000']; F.clear()
K2='Rx* w = fn_00b172ac(t, r); Op q(w); if (w) fn_00c6ed08(&o->a40, q);'; assert K2 in c
G='{ Op w((Rx*)o); fn_00c6eb6c(&m->a, w); }'
for n,b in (('a',c),('c',c.replace(G,'fn_00c6eb6c(&m->a, Op((Rx*)o));'))):
  add(n+'0',b.replace(K2,'Rx* w = fn_00b172ac(t, r); const Op& q = Op(w); if (w) fn_00c6ed08(&o->a40, q);'))
  add(n+'1',b.replace(K2,'Rx* w = fn_00b172ac(t, r); const Op& q = w; if (w) fn_00c6ed08(&o->a40, q);'))
  add(n+'2',b.replace(K2,'Rx* w = fn_00b172ac(t, r); const Op& q = Op(w); if (w == 0) break; fn_00c6ed08(&o->a40, q);'))
  add(n+'3',b.replace(K2,'Rx* w = fn_00b172ac(t, r); ad(&o->a40, w, Op(w));').replace('void f(void* t','static inline void ad(Ar<Op>* o, Rx* w, const Op& q) { if (w) fn_00c6ed08(o, q); }\nvoid f(void* t'))
  add(n+'4',b.replace(K2,'Op q; Rx* w = fn_00b172ac(t, r); q.p = w; if (w) { fn_00b2df78(w); fn_00c6ed08(&o->a40, q); }').replace('Op() : p(0) {}','Op() {}'))
  add(n+'5',b.replace(K2,K2))
def ad2(k,t): F.setdefault('00b16784',[]).append((k,t))
H1='if (ty <= 7) m = tb_00b16784[ty];'
CA='fn_00b0bc8c(q, k, ty, n, off); off += m * n;'; assert CA in o16
for i,(x,y) in enumerate((('',''),('u8 n = r->g1();','u32 n = r->g1();'),(CA,CA.replace('m * n','n * m')),('void fn_00b0bc8c(','int fn_00b0bc8c('),('u8 ty; u32 m','u8 ty; int m'),(CA,'{ u32 o2 = off; off += m * n; fn_00b0bc8c(q, k, ty, n, o2); }'),(CA,'fn_00b0bc8c(q, k, ty, n, off); off = off + bs(m, n);'))):
  for j,tb in enumerate((H1,'m = sz(ty);')):
    t=o16.replace(x,y,1).replace(H1,tb) if x else o16.replace(H1,tb)
    if j: t=t.replace('u32 m = 0;','u32 m;').replace('int m = 0;','int m;')
    t=t.replace('void f(T* t','static inline u32 bs(u32 a, u32 b) { return a * b; }\nstatic inline u32 sz(u8 t) { switch (t) { case 0: case 1: case 2: case 3: case 4: case 5: case 6: case 7: return tb_00b16784[t]; } return 0; }\nvoid f(T* t')
    ad2('%d%d'%(i,j),t)
if __name__=='__main__': main()
