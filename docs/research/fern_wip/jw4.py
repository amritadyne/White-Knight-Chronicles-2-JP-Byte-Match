from hv1 import *; from hpre import H; from cds import cds
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
struct Tr { hkV a, b, c, d; }; struct Rt { hkV a, b, c; }; extern "C" void qfr(hkV* q, const Rt* r) __asm__("fn_01057564");
struct St { hkV a, b, c, d, e; }; struct Ms { Tr a; St m_64; hkV m_144; };
void f_(const Tr& t, Ms* m) { m->m_144.zero(); hkV q; qfr(&q, (const Rt*)&t); const hkV* const g = (const hkV*)&t; hkV* const h = (hkV*)m; /*r*/const hkV &tb = g[1], &tc = g[2]; m->a.a = t.a; m->a.b = tb; m->a.c = tc; m->a.d = t.d; St& s = m->m_64; s.c = q; s.d = q; float& w3 = ((float*)&s.a)[3]; const float k = w3; hkV r; { const hkV& e = s.e; const V4 xx = vec_splat(e.q, 0), yy = vec_splat(e.q, 1), zz = vec_splat(e.q, 2); V4 x = vec_madd(xx, t.a.q, ZERO()); x = vec_madd(yy, tb.q, x); x = vec_madd(zz, tc.q, x); r.q = vec_add(t.d.q, x); } hkV& sb = s.b; s.a = r; sb = r; w3 = k; ((int*)&sb)[3] = 0; }
// as ._Z2f_RK2TrP2Ms 00fd0bd4
'''
r=cds('00fd0bd4',A,[
('s','St& s = m->m_64;',['St& s = *(St*)(h + 4);','St* const sp_ = &m->m_64; St& s = *sp_;']),
('w','float& w3 = ((float*)&s.a)[3];',['float* const wp = (float*)&s.a; float& w3 = wp[3];','float& w3 = ((float*)m)[19];','float& w3 = ((float*)(h + 4))[3];','float& w3 = *(float*)((char*)m + 76);','float& w3 = ((float*)&m->m_64)[3];']),
('sb','hkV& sb = s.b;',['hkV& sb = h[5];','hkV& sb = (&s.a)[1];','hkV& sb = *(hkV*)((char*)m + 80);']),
('sd','s.c = q; s.d = q;',['s.d = q; s.c = q;','(&s.a)[2] = q; (&s.a)[3] = q;']),
('st','s.a = r; sb = r;',['s.a = r; sb = s.a;','sb = s.a = r;']),
('r','vec_add(t.d.q, x)',['vec_add(x, t.d.q)']),
('rr','hkV r; {',['hkV& r = s.a; {']),
('cp','m->a.a = t.a; m->a.b = tb; m->a.c = tc; m->a.d = t.d;',['(&m->a.a)[0] = t.a; (&m->a.a)[1] = tb; (&m->a.a)[2] = tc; (&m->a.a)[3] = t.d;','h[0] = t.a; h[1] = tb; h[2] = tc; h[3] = t.d;','*h = g[0]; h[1] = tb; h[2] = tc; h[3] = g[3];']),
('z','((int*)&sb)[3] = 0;',['((float*)&sb)[3] = 0.0f;','((int*)h)[23] = 0;']),
('g','const hkV* const g = (const hkV*)&t;',['const hkV* const g = &t.a;'])],secs=110,out='hp/jw4'); raw(r,n=0,m=70)
