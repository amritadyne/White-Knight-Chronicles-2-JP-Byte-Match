from hv1 import *; from hpre import H; import itertools
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
struct Tr { hkV a, b, c, d; }; struct Rt { hkV a, b, c; }; extern "C" void qfr(hkV* q, const Rt* r) __asm__("fn_01057564");
struct St { hkV a, b, c, d, e; }; struct Ms { Tr a; St m_64; hkV m_144; };
void f_(const Tr& t, Ms* m) { X }
// as ._Z2f_RK2TrP2Ms 00fd0bd4
'''
RT=['const hkV* const g = &t.a; const hkV &ta = g[0], &tb = g[1], &tc = g[2], &td = g[3];','const hkV* const g = (const hkV*)&t; const hkV &ta = t.a, &tb = g[1], &tc = g[2], &td = t.d;','const hkV* const g = (const hkV*)&t; const hkV &ta = g[0], &tb = g[1], &tc = g[2]; const hkV &td = t.d;']
CP=['m->a.a = ta; m->a.b = tb; m->a.c = tc; m->a.d = td;','hkV* const h = (hkV*)m; h[0] = ta; h[1] = tb; h[2] = tc; h[3] = td;']
W=['float* const w = (float*)&s.a; float& w3 = w[3]; const float k = w3;','float* const w = (float*)&m->m_64.a; float& w3 = w[3]; const float k = w3;','float* const w = &((float*)&s.a)[3]; float& w3 = *w; const float k = *w;','float& w3 = *(float*)((char*)&s.a + 12); const float k = w3;','float& w3 = ((float*)m)[19]; const float k = w3;']
EN=['s.a = r; s.b = r; w3 = k; ((int*)&s.b)[3] = 0;','hkV &sb = (&s.a)[1]; s.a = r; sb = r; w3 = k; ((int*)&sb)[3] = 0;','hkV &sb = s.b; s.a = r; sb = s.a; w3 = k; ((int*)&sb)[3] = 0;','hkV &sb = ((hkV*)m)[5]; s.a = r; sb = r; w3 = k; ((int*)&sb)[3] = 0;','hkV &sb = ((hkV*)m)[5]; s.a = r; sb = r; w3 = k; ((float*)&sb)[3] = 0.0f;']
SS=['St& s = m->m_64;','St& s = *(St*)((hkV*)m + 4);']
J=[]
for (a,p),(b,c),(d,ss),(e,w),(f,en) in itertools.product(enumerate(RT),enumerate(CP),enumerate(SS),enumerate(W),enumerate(EN)):
  x='m->m_144.zero(); hkV q; qfr(&q, (const Rt*)&t); '+p+' '+c+' '+ss+' s.c = q; s.d = q; '+w+' hkV r; { const V4 xx = vec_splat(s.e.q, 0), yy = vec_splat(s.e.q, 1), zz = vec_splat(s.e.q, 2); V4 x = vec_madd(xx, ta.q, ZERO()); x = vec_madd(yy, tb.q, x); x = vec_madd(zz, tc.q, x); r.q = vec_add(td.q, x); } '+en
  J.append((A.replace('X }',x+' }'),(a,b,d,e,f)))
init('00fd0bd4',J[0][0]); R=ev(J,out='hp/v_00fd0bd4',top=5); j=min(range(len(R)),key=lambda k:R[k][1]); print(R[j]);open(S+'/hp/v_00fd0bd4.cpp','w').write(J[j][0]); raw(J[j][0],n=0,m=70)
