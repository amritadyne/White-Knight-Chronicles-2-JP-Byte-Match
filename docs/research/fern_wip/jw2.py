from hv1 import *; from hpre import H; import itertools
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
struct Tr { hkV a, b, c, d; }; struct Rt { hkV a, b, c; }; extern "C" void qfr(hkV* q, const Rt* r) __asm__("fn_01057564");
struct St { hkV a, b, c, d, e; }; struct Ms { Tr a; St m_64; hkV m_144; };
TP
void f_(const Tr& t, Ms* m) { X }
// as ._Z2f_RK2TrP2Ms 00fd0bd4
'''
TP=['static inline void tp(hkV& o, const Tr& t, const hkV& p) { const hkV &a = (&t.a)[0], &b = (&t.a)[1], &c = (&t.a)[2], &d = (&t.a)[3]; const V4 xx = vec_splat(p.q, 0), yy = vec_splat(p.q, 1), zz = vec_splat(p.q, 2); V4 x = vec_madd(xx, a.q, ZERO()); x = vec_madd(yy, b.q, x); x = vec_madd(zz, c.q, x); o.q = vec_add(d.q, x); }',
'static inline void tp(hkV& o, const Tr& t, const hkV& p) { const V4 xx = vec_splat(p.q, 0), yy = vec_splat(p.q, 1), zz = vec_splat(p.q, 2); V4 x = vec_madd(xx, t.a.q, ZERO()); x = vec_madd(yy, t.b.q, x); x = vec_madd(zz, t.c.q, x); o.q = vec_add(t.d.q, x); }']
CP=['m->a = t;','const hkV &ta = (&t.a)[0], &tb = (&t.a)[1], &tc = (&t.a)[2], &td = (&t.a)[3]; (&m->a.a)[0] = ta; (&m->a.a)[1] = tb; (&m->a.a)[2] = tc; (&m->a.a)[3] = td;','const hkV &ta = t.a, &tb = (&t.a)[1], &tc = (&t.a)[2], &td = t.d; m->a.a = ta; m->a.b = tb; m->a.c = tc; m->a.d = td;']
TT=['tp(XX, t, s.e);','{ const V4 xx = vec_splat(s.e.q, 0), yy = vec_splat(s.e.q, 1), zz = vec_splat(s.e.q, 2); V4 x = vec_madd(xx, ta.q, ZERO()); x = vec_madd(yy, tb.q, x); x = vec_madd(zz, tc.q, x); XX.q = vec_add(td.q, x); }']
W=['float& w = ((float*)&s.a)[3]; const float k = w; TT s.b = s.a; w = k;','float& w = ((float*)&s.a)[3]; const float k = w; hkV r; TT s.a = r; s.b = r; w = k;','float& w = ((float*)&s.a)[3]; const float k = w; TT hkV& sb = s.b; sb = s.a; w = k; ((int*)&sb)[3] = 0;','float& w = ((float*)&s.a)[3]; const float k = w; hkV r; TT hkV &sa = s.a, &sb = s.b; sa = r; sb = r; w = k; ((int*)&sb)[3] = 0;']
QQ=['s.c = q; s.d = q;','s.d = s.c = q;']
SS=['St& s = m->m_64;','St& s = *(St*)((char*)m + 64);']
J=[]
for (a,p),(b,c),(d,tt),(e,w),(f,qq) in itertools.product(enumerate(TP),enumerate(CP),enumerate(TT),enumerate(W),enumerate(QQ)):
  if d==1 and (a or b==0): continue
  z='' if e>1 else ' ((int*)&s.b)[3] = 0;'
  x='m->m_144.zero(); hkV q; qfr(&q, (const Rt*)&t); '+c+' '+SS[0]+' '+qq+' '+w.replace('TT',tt.replace('XX','r' if e%2 else 's.a'))+z
  J.append((A.replace('TP',p).replace('X }',x+' }'),(a,b,d,e,f)))
init('00fd0bd4',J[0][0]); R=ev(J,out='hp/v_00fd0bd4',top=5); j=min(range(len(R)),key=lambda k:R[k][1]); print(R[j]);open(S+'/hp/v_00fd0bd4.cpp','w').write(J[j][0]); raw(J[j][0],n=0,m=70)
