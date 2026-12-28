from hv1 import *; from pm import PM2 as A; import itertools,random; from pmk import *
s=A+'''OV
static inline V4 hs4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }
static inline V4 lsv(float f) { UF u; u.f[0] = f; return u.q; } static inline SR lsr(float f) { UF u; u.f[0] = f; return SR(u.q); } struct S2 { V4 v; S2(float f) { UF u; u.f[0] = f; v = u.q; } };
struct Ep { u32 z[6]; float e; }; extern Ep ep_ __asm__("lbl_EP");
struct Qs { W t, r, s; };
static inline void lp(W& o, const W& a, const W& b, LT t) { LP }
static inline void nrm(W& v) { NR }
static inline float d4(const W& a, const W& b) { return fst(hs4(vec_madd(a.q, b.q, ZERO()))); }
static inline void nq(W& v) { NQ }
static inline void sl(W& o, const W& a, const W& b_, LT t) { SL }
static inline void bl(Qs& o, const Qs& a, const Qs& b, LT t) { BL }
void f(u32 n, const Qs* a, const Qs* b, float w, Qs* o) { TT FF }
// as ._Z1fjPK2QsS1_fPS_ 00f7ca78
'''.replace('lbl_EP','lbl_'+EPA if 0 else 'g_0141e160')
OV=['static inline V4 o1() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }','extern const V4 o1x __asm__("lbl_012288e0"); static inline V4 o1() { return o1x; }','extern const float o1f[4] __asm__("lbl_012288e0"); static inline V4 o1() { return *(const V4*)o1f; }']
IDQ=['static const V4 iq_ = {0.0f,0.0f,0.0f,1.0f}; ','extern const V4 iq_ __asm__("lbl_0120e210"); ','extern const float iqf_[4] __asm__("lbl_0120e210"); \n#define iq_ (*(const V4*)iqf_)\n']
LT=[('float','sp(t)','const float tl = w;'),('V4','vec_splat(t, 0)','UF u_; u_.f[0] = w; const V4 tl = u_.q;'),('const V4&','vec_splat(t, 0)','UF u_; u_.f[0] = w; const V4 tl = u_.q;'),('const SR&','vec_splat(t.v, 0)','UF u_; u_.f[0] = w; const SR tl(u_.q);'),('SR','vec_splat(t.v, 0)','UF u_; u_.f[0] = w; const SR tl(u_.q);')]
LT+=[('V4','vec_splat(t, 0)','const V4 tl = lsv(w);'),('const V4&','vec_splat(t, 0)','const V4 tl = lsv(w);'),('const SR&','vec_splat(t.v, 0)','const SR tl(lsv(w));'),('const SR&','vec_splat(t.v, 0)','const SR tl = lsr(w);'),('const S2&','vec_splat(t.v, 0)','const S2 tl(w);'),('S2','vec_splat(t.v, 0)','const S2 tl(w);')]
BP=[0,1,2]
LP=['const V4 s = SPT; const V4 x = vec_madd(vec_sub(o1(), s), a.q, ZERO()); vec_st(vec_madd(s, b.q, x), 0, &o.q);','const V4 s = SPT; V4* p = &o.q; const V4 x = vec_madd(vec_sub(o1(), s), a.q, ZERO()); *p = vec_madd(s, b.q, x);','const V4 s = SPT; const V4 x = vec_madd(vec_sub(o1(), s), a.q, ZERO()); o.q = vec_madd(s, b.q, x);','const V4 s = SPT; o.q = vec_madd(s, b.q, vec_madd(vec_sub(o1(), s), a.q, ZERO()));','const V4 s = SPT, m = vec_sub(o1(), s); o.q = vec_madd(s, b.q, vec_madd(m, a.q, ZERO()));']
NR=['muls(v, v, vec_splat(isq(hs4(vec_madd(v.q, v.q, ZERO()))), 0));','const V4 k = vec_splat(isq(hs4(vec_madd(v.q, v.q, ZERO()))), 0); v.q = vec_madd(v.q, k, ZERO());']
NQ=['UF u; u.q = hs4(vec_madd(v.q, v.q, ZERO())); if (u.f[0] < ep_.e) v.q = iq_; else nrm(v);','const float e = ep_.e; UF u; u.q = hs4(vec_madd(v.q, v.q, ZERO())); if (u.f[0] < e) v.q = iq_; else nrm(v);','const float e = ep_.e; if (d4(v, v) < e) v.q = iq_; else nrm(v);','if (d4(v, v) < ep_.e) { v.q = iq_; } else { nrm(v); }','if (d4(v, v) < ep_.e) { v.q = iq_; return; } nrm(v);']
SL=['const V4 s = SPT; const V4 y = b_.q; W q; q.q = y; if (d4(a, q) < 0.0f) muls(q, q, sp(-1.0f)); const V4 r = vec_madd(s, q.q, vec_madd(vec_sub(o1(), s), a.q, ZERO())); vec_st(r, 0, &o.q); ','const W* ar = &a; const W* br = &b_; W q; q.q = br->q; if (d4(*ar, q) < 0.0f) muls(q, q, sp(-1.0f)); const V4 s = SPT; vec_st(vec_madd(s, q.q, vec_madd(vec_sub(o1(), s), ar->q, ZERO())), 0, &o.q); ','W b; b = b_; const float d = d4(a, b); if (d < 0.0f) muls(b, b, sp(-1.0f)); lp(o, a, b, t); ','const V4 q0 = b_.q; W b; b.q = q0; if (d4(a, b) < 0.0f) b.mul(b, -1.0f); const V4 s = SPT; o.q = vec_madd(s, b.q, vec_madd(vec_sub(o1(), s), a.q, ZERO())); ','W b = b_; if (d4(a, b) < 0.0f) b.mul(b, -1.0f); lp(o, a, b, t); ','const float d = d4(a, b_); W b = b_; if (d < 0.0f) b.mul(b, -1.0f); lp(o, a, b, t); ','V4 q = b_.q; if (fst(hs4(vec_madd(a.q, q, ZERO()))) < 0.0f) q = vec_madd(q, sp(-1.0f), ZERO()); const V4 s = SPT; o.q = vec_madd(s, q, vec_madd(vec_sub(o1(), s), a.q, ZERO())); ']
BL=['const W& ar = a.r; const W& br = b.r; W& v = o.r; const V4 y = br.q; lp(o.t, a.t, b.t, t); { W q; q.q = y; if (d4(ar, q) < 0.0f) muls(q, q, sp(-1.0f)); lp(v, ar, q, t); } lp(o.s, a.s, b.s, t); { NQI } ','lp(o.t, a.t, b.t, t); W& v = o.r; const W& ar = a.r; const W& br = b.r; W q = br; if (d4(ar, q) < 0.0f) muls(q, q, sp(-1.0f)); lp(v, ar, q, t); lp(o.s, a.s, b.s, t); { NQI } ','lp(o.t, a.t, b.t, t); sl(o.r, a.r, b.r, t); lp(o.s, a.s, b.s, t); { W& v = o.r; NQI } ','lp(o.t, a.t, b.t, t); W& v = o.r; sl(v, a.r, b.r, t); lp(o.s, a.s, b.s, t); NQI ','lp(o.t, a.t, b.t, t); sl(o.r, a.r, b.r, t); lp(o.s, a.s, b.s, t); W& r = o.r; nq(r); ','lp(o.t, a.t, b.t, t); const W& ar = a.r; const W& br = b.r; W& r = o.r; sl(r, ar, br, t); lp(o.s, a.s, b.s, t); nq(r); ','lp(o.t, a.t, b.t, t); { const W& ar = a.r; const W& br = b.r; sl(o.r, ar, br, t); } lp(o.s, a.s, b.s, t); nq(o.r); ','lp(o.t, a.t, b.t, t); sl(o.r, a.r, b.r, t); lp(o.s, a.s, b.s, t); nq(o.r); ','lp(o.t, a.t, b.t, t); W& r = o.r; sl(r, a.r, b.r, t); lp(o.s, a.s, b.s, t); nq(r); ']
FF=['for (u32 i = 0; i < n; i++) { Qs& oo = o[i]; bl(oo, a[i], b[i], tl); }','for (u32 i = 0; i < n; i++, a++, b++, o++) bl(*o, *a, *b, tl);','do { bl(*o, *a, *b, tl); } while (0);','for (int i = 0; i < (int)n; i++) bl(o[i], a[i], b[i], tl);','for (u32 i = 0; i < n; i++) { Qs* p = o; p += i; bl(*p, a[i], b[i], tl); }','for (u32 i = 0; i < n; i++) { const Qs& x = a[i]; const Qs& y = b[i]; Qs& z = o[i]; bl(z, x, y, tl); }','for (u32 i = 0; i < n; i++) { bl(*(o + i), *(a + i), *(b + i), tl); }','for (u32 i = 0; i < n; i++) { bl(*(Qs*)((char*)o + i * 48), a[i], b[i], tl); }','for (u32 i = 0; i < n; i++) bl(o[i], a[i], b[i], tl);','for (u32 i = 0; i < n; i++) { Qs& oo = o[i]; bl(oo, a[i], b[i], tl); }','for (u32 i = 0; i < n; i++) { const Qs& x = a[i]; const Qs& y = b[i]; bl(o[i], x, y, tl); }','for (u32 i = 0; i != n; i++) bl(o[i], a[i], b[i], tl);']
OPS=[OV,IDQ,LT,LP,NR,NQ,SL,BL,FF,KD,IQ,BP]
def mk(x):
  ov,idq,lt,l,n,nq,sl,bl,ff,kd,iq=[OPS[i][x[i]] for i in range(11)]; bp=x[11]
  bl=bl.replace('NQI',nq.replace('return;','')); t=s.replace('\nOV\n','\n'+ov+idq+'\n').replace('{ LP }','{ '+l+' }').replace('{ NR }','{ '+n+' }').replace('{ NQ }','{ '+nq+' }').replace('{ SL }','{ '+sl+'}').replace('{ BL }','{ '+bl+'}').replace('TT FF',lt[2]+' '+ff).replace('LT t',lt[0]+' t').replace('SPT',lt[1])
  if bp==1: t=t.replace('{ '+lt[2]+' ','{ const float tl = w; ',1).replace('static inline void bl(Qs& o, const Qs& a, const Qs& b, %s t) { '%lt[0],'static inline void bl(Qs& o, const Qs& a, const Qs& b, float w) { '+lt[2].replace('tl','t')+' ')
  if bp==2: t=t.replace('void f(u32 n,','static inline void f0(u32 n, const Qs* a, const Qs* b, %s tl, Qs* o) { %s }\nvoid f(u32 n,'%(lt[0],ff)).replace(lt[2]+' '+ff+' }\n// as',lt[2]+' f0(n, a, b, tl, o); }\n// as')
  return kinds(t,kd,iq)
LT=LT[5:]; OPS[2]=LT
init('00f7ca78',mk((0,)*12))
exec(open(S+'/rsd.py').read())
