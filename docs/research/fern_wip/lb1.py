import u3,itertools; from u3 import *
def A_(a,k,s): F.setdefault(a,[]).append((k,s))
z=dict(F['00b16784'])['0']; F.clear()
i=z.index('void f(T* t'); pre=z[:i]; 
RB={'a':'u32 b; r->v16(&b, 4);','b':'u32 b = r->g4();'}
N={'a':'u8 n = r->g1();','b':'u8 n; r->v16(&n, 1);','c':'u32 n = r->g1();'}
SM={'a':'off += m * n;','b':'u32 e = m * n; off += e;','c':'off += (u32)n * m;','d':'off += (u16)(m * n);'}
T1={'a':('u32 m = 0;','if (ty <= 7) m = tb_00b16784[ty];'),'b':('','u32 m = tz(ty);'),'c':('u32 m; m = 0;','switch (ty <= 7) { case 1: m = tb_00b16784[ty]; }')}
OF={'a':'u32 off = 0; for (u32 i = 0; i < b; i++)','b':'u16 off = 0; for (u32 i = 0; i < b; i++)','c':'u32 i = 0; u32 off = 0; for (; i < b; i++)','d':'u32 off = 0; for (u32 i = 0; b > i; i++)'}
Z={'a':'u32 z = t->f12; fn_00b0b53c(q, t->fc->v5(p, n, &z));','b':'fn_00b0b53c(q, t->cv(p, n));'}
pre=pre.replace('struct T { Fc* fc; int y[2]; u32 f12; };','struct T { Fc* fc; int y[2]; u32 f12; void* cv(const void* p, u32 n) { u32 z = f12; return fc->v5(p, n, &z); } };')
pre+='static inline u32 tz(u8 t) { u32 m = 0; if (t <= 7) m = tb_00b16784[t]; return m; }\n'
for rb,n,s,t1,of,zz in itertools.product(RB,N,SM,T1,OF,Z):
  if sum(x!='a' for x in (rb,n,s,t1,of,zz))>2 : continue
  A_('00b16784',rb+n+s+t1+of+zz,pre+'void f(T* t, Rd* r, O* o) { u32 a = r->g4(); %s if (b == 0) { fn_00b15e24("x"); return; } Q* q = new Q; %s { u16 k; u8 ty; %s r->v16(&k, 2); r->v16(&ty, 1); %s %s fn_00b0bc8c(q, k, ty, n, off); %s } fn_00b0ade8(q, a, off); r->en(); while (r->nx(0)) { switch (r->kd()) { case 14: { u32 n = r->v10(); const void* p = r->v18(n); %s break; } } } r->lv(); fn_00c6e4fc(&o->l, Op((Rx*)q)); }\n// as ._Z1fP1TP2RdP1O 00b16784\n'%(RB[rb],OF[of],T1[t1][0],N[n],T1[t1][1],SM[s],Z[zz]))
if __name__=='__main__': main()
