import my3; from my3 import *
F.clear()
from mam import main
import itertools as it
VC='struct M3 { vf a, b, c; };\nstatic inline void vc(void* r, const void* m) { vf* d = (vf*)r; const vf* s = (const vf*)m; *d++ = *s++; *d = *s; d[1] = s[1]; }\nstatic inline void vc2(void* r, const void* m) { *(vf*)r = *(const vf*)m; vf* d = (vf*)r + 1; const vf* s = (const vf*)m + 1; *d = *s; d[1] = s[1]; }\n'
P=[];Q=[]
for ne in NF:
  for cp in ('vc(r, m);','vc2(r, m);'):
   for st in ('p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = VV; p->u.s.g = (u32)r;',):
    b='%s M3* r = (M3*)fn_00b32654(c->b, 48); %s %s Bf* q = c->b; q->set = false; q->cur = q->last + 16;'%(ne,cp,st)
    H4=SA+HN2.replace('typedef vector float vf;','')+EX+VF+VC
    P.append(H4+'void f(C* c, const M3* m, u32 v) { %s }'%b.replace('VV','v')); Q.append(H4+'void f(C* c, const M3* m) { %s }'%b.replace('VV','0'))
C('00b05574','P1CPK2M3j',*P); C('00b066c4','P1CPK2M3',*Q)
P=[]
D={'t0':'vec_mergel(m->a, m->c)','t1':'vec_mergel(m->b, m->d)','t2':'vec_mergeh(m->a, m->c)','t3':'vec_mergeh(m->b, m->d)'}
R4={'d':'vec_mergel(t0, t1)','c':'vec_mergeh(t0, t1)','b':'vec_mergel(t2, t3)','a':'vec_mergeh(t2, t3)'}
for o in ('badc','bacd','abdc','abcd','dcba','cdba','dcab'):
 for q in it.permutations(('t0','t1','t2','t3')):
  h='struct M4 { vf a, b, c, d; };\nstatic inline void tr(M4* r, const M4* m) { %s %s }\n'%(' '.join('vf %s = %s;'%(x,D[x]) for x in q),' '.join('r->%s = %s;'%(x,R4[x]) for x in o))
  P.append(SA+'#include <altivec.h>\n'+HV+VC+h+'void f(C* c, const M4* m) { M4 k; tr(&k, m); Pk* p = (Pk*)fn_00c62684(c, 16); M3* r = (M3*)fn_00b32654(c->b, 48); vc(r, &k); p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = 0; p->u.s.g = (u32)r; %s }'%(END%16))
C('00b034f0','P1CPK2M4',*P)
P=[]
IN=['static inline void* cp(Bf* b, const u32* s) { u32* a = (u32*)fn_00b32654(b, 16); a[0] = s[0]; a[1] = s[1]; a[2] = s[2]; a[3] = s[3]; return a; }','struct Q { u32 v[4]; inline Q(const u32* s) { v[0] = s[0]; v[1] = s[1]; v[2] = s[2]; v[3] = s[3]; } }; static inline void* cp(Bf* b, const u32* s) { return new (fn_00b32654(b, 16)) Q(s); }','struct Q { union { u32 v[4]; vf q; }; inline void set(const u32* s) { v[0] = s[0]; v[1] = s[1]; v[2] = s[2]; v[3] = s[3]; } }; static inline Q* cp(Bf* b, const u32* s) { Q* q = (Q*)fn_00b32654(b, 16); q->set(s); return q; }','struct Q { union { u32 v[4]; vf q; }; }; static inline Q* cp(Bf* b, const u32* s) { Q* q = (Q*)fn_00b32654(b, 16); for (int i = 0; i < 4; i++) q->v[i] = s[i]; return q; }']
for i in IN:
 for st in ('WW p->u.i.v = 0; p->n = 16; p->u.i.e = i + 9; p->t = 25;','p->t = 25; p->n = 16; p->u.s.c = 0; p->u.s.d = 0; p->u.i.e = i + 9; WW','p->u.s.c = 0; p->u.s.d = 0; p->n = 16; p->t = 25; p->u.i.e = i + 9; WW'):
  for w in ('((vf*)p)[1] = *(vf*)d;','*(vf*)(p + 1) = *(const vf*)d;'):
   for sig in ('Pk* p = (Pk*)fn_00c62684(c, 32);',):
    P.append(SA+HV+i+'\nvoid f(C* c, u32 i, const u32* v) { void* d = cp(c->b, v); %s %s %s }'%(sig,st.replace('WW',w),END%32))
    P.append(SA+HV+i+'\nstatic inline void pw(C* c, u32 i, const void* d) { %s %s %s }\nvoid f(C* c, u32 i, const u32* v) { pw(c, i, cp(c->b, v)); }'%(sig,st.replace('WW',w),END%32))
C('00b027c4','P1CjPKj',*P)
if __name__=='__main__': main()
