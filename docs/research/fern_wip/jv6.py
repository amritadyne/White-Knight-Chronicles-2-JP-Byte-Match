from hv1 import *
s=open(S+'/hp/v_00d93b88.cpp').read(); init('00d93b88',s); W='union { u32 u[4]; V4 q; } w; w.q = o->q; w.u[3] = ix[0] | 0x3f000000; o->q = w.q;'; assert W in s
A='static inline void am('
def h(x): return s.replace(A,x+'\n'+A,1)
V=[h('static inline void sw(hkV& o, u32 k) { union { u32 u[4]; V4 q; } w; w.q = o.q; w.u[3] = k | 0x3f000000; o.q = w.q; }').replace(W,'sw(*o, ix[0]);'),
h('static inline void sw(hkV& o, int k) { union { int u[4]; V4 q; } w; w.q = o.q; w.u[3] = k | 0x3f000000; o.q = w.q; }').replace(W,'sw(*o, ix[0]);'),
s.replace(W,'{ '+W+' }'),s.replace('for (int i = 0; i < n; i++) {','union { u32 u[4]; V4 q; } w; for (int i = 0; i < n; i++) {').replace('union { u32 u[4]; V4 q; } w; w.q = o->q;','w.q = o->q;')]
V+=[v.replace('union { float f[4]; V4 q; } m; m.f[0] = f; o.q = vec_madd(a.q, vec_splat(m.q, 0), o.q);',y) for v in V[:3] for y in ('V4 k; { union { float f[4]; V4 q; } m; m.f[0] = f; k = m.q; } o.q = vec_madd(a.q, vec_splat(k, 0), o.q);','o.q = vec_madd(a.q, vec_splat(ls(f), 0), o.q);')]
V=[v.replace(A,'static inline V4 ls(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return m.q; }\n'+A,1) for v in V]
ev([(v,i) for i,v in enumerate(V)],out='hp/jv6'); raw(open(S+'/hp/jv6.cpp').read(),n=0,m=60)
