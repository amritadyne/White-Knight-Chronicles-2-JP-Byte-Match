s0=open(__import__('os').environ['S']+'/u2/rg6.py').read(); exec(s0[:s0.index("V=[]; W=[]")])
h=h.replace('Gm g_01550498_;','struct Lg { u64* m; Lg(u64* p) : m(p) { fn_0105af08(m, 0); } ~Lg() { fn_0105af28(m); } }; struct L2 { u64& m; L2(u64& p) : m(p) { fn_0105af08(&m, 0); } ~L2() { fn_0105af28(&m); } };\nstruct Mx { u64 x[3]; void lk() { fn_0105af08(this, 0); } void ul() { fn_0105af28(this); } }; struct L3 { Mx* m; L3(Mx* p) : m(p) { m->lk(); } ~L3() { m->ul(); } };\nGm g_01550498_;')
B2='if (!s->ok()) { fn_00bcdc80("global SharedBuffer object!!! "); TW } s->cl(); '.replace('TW',TW)
h2=h.replace('void* m_44; }','void* m_44; int ok() { return fn_00b31d50(m_44); } void cl() { fn_00b3227c(this); } }')
V=[]
for bb in (B,B2):
 for g in ('Lg l(g_01550498_.m); ','L2 l(*g_01550498_.m); ','L3 l((Mx*)g_01550498_.m); '): V.append(h2+'void f(Sb* s) { '+g+bb+' }\n// as ._Z1fP2Sb 00b2f3c0\n')
 V.append(h2+'void f(Sb* s) { Mx* m = (Mx*)g_01550498_.m; m->lk(); '+bb+' m->ul(); }\n// as ._Z1fP2Sb 00b2f3c0\n')
 V.append(h2+'static inline void bd(Sb* s) { '+bb+' }\nvoid f(Sb* s) { fn_0105af08(g_01550498_.m, 0); bd(s); fn_0105af28(g_01550498_.m); }\n// as ._Z1fP2Sb 00b2f3c0\n')
for fl in (['-O2'],['-O2','-fno-exceptions'],['-O3']):
  r,D=bat.score('00b2f3c0',V,fl=fl); print(fl,r)
