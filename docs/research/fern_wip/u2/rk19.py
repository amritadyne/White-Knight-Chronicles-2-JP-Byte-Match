from rf1 import *
import tryd
s0=open(S+'/u2/rk16.py').read(); exec(s0[s0.index("s0=open"):s0.index("QS=")]); 
V=[];N=[]
Q0='struct Qi { u32 a, b, c, d; void set(const Qi& o) { b = o.b; c = o.c; } void s2(const Qi& o) { d = o.d; a = o.a; } };'
Q1='struct Pq { u32 b, c; Pq& operator=(const Pq& o) { b = o.b; c = o.c; return *this; } }; struct Qi { u32 a; Pq p; u32 d; };'
Q2='struct Pq { u32 b, c; }; struct Qi { u32 a; Pq p; u32 d; };'
Q3='struct Bq { u32 a, b, c; }; struct Qi : Bq { u32 d; };'
Q4='struct Bq { u32 a, b, c; }; struct Qi : Bq { u32 d; Qi& operator=(const Qi& o) { d = o.d; Bq::operator=(o); return *this; } };'
Q5='struct Qi { u32 a, b, c, d; Qi& operator=(const Qi& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };'
Q6='struct Pq { u32 a, b; }; struct Qi { Pq p; Pq q; };'
Q7='struct Qi { u32 a, b, c; float d; };'
Q8='struct Qi { u32 a, b, c, d; }; template <class T> inline void sw(T& a, const T& b) { a = b; }'
L=[(Q0,'o->s2(*s); o->set(*s);'),(Q0,'o->set(*s); o->s2(*s);'),(Q0,'o->a = s->a; o->set(*s); o->d = s->d;'),(Q0,'*o = *s;'),(Q0,'o->a = s->a; o->b = s->b; o->c = s->c; o->d = s->d;'),(Q1,'*o = *s;'),(Q1,'o->a = s->a; o->p = s->p; o->d = s->d;'),(Q2,'*o = *s;'),(Q3,'*o = *s;'),(Q3,'*(Bq*)o = *s; o->d = s->d;'),(Q4,'*o = *s;'),(Q5,'*o = *s;'),(Q6,'*o = *s;'),(Q7,'*o = *s;'),(Q8,'sw(*o, *s);'),(Q0,'Qi t = *s; *o = t;'),(Q0,'u32 a = s->a, b = s->b, c = s->c, d = s->d; o->a = a; o->b = b; o->c = c; o->d = d;'),(Q0,'u32 d = s->d, a = s->a, b = s->b, c = s->c; o->d = d; o->a = a; o->b = b; o->c = c;')]
for qs,cp in L:
  for l in ('for (int i = 0; i < k; i++) { if (i == mx) { k = i; break; } CP s++; o++; }','int i = 0; for (; i < k; s++, o++) { if (i == mx) { k = i; break; } i++; CP }','for (int i = 0; i < k; i++, o++, s++) { if (mx == i) { k = i; break; } CP }'):
    b='u32 f(u32 x, Qi* out, int mx) { if (x > 31) '+TW+' Sb* b = g_b + x; u32 n = fn_00b31d50(b) + 16; void* q0 = fn_00b2e4dc(n * 16, 16); u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); Qi* s = (Qi*)q0; Qi* o = out; '+l.replace('CP',cp)+' fn_00b2e380(q0, n * 16); return k; }'
    V.append(h.replace('struct Qi { u32 a, b, c, d; };',qs)+b+'\n// as ._Z1fjP2Qii 00b2e890\n'); N.append((qs[:50],cp,l[:45]))
r=tryd.score('00b2e890',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1800]); open(S+'/keep/qz_00b2e890.cpp','w').write(V[i])
