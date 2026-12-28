from hv1 import *; import gmk,itertools
s=open(S+'/hp/jo9_1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as'); J=[]
IX=['const int ix = m_s->m_16.n;','int ix = m_s->m_16.n;','const s64 ix = m_s->m_16.n;','const u32 ix = m_s->m_16.n;','const long ix = m_s->m_16.n;','int ix; { int* const p = &ix; *p = m_s->m_16.n; }','const int ix = m_s->m_16.size();','const int ix = ((const CK*)this)->m_s->m_16.n;','const int ix = m_s->m_16.n; const int iy = ix;']
OP=['o(21); o(id);','m_s->m_28.pb(21); m_s->m_28.pb(id);','m_s->oi(21); m_s->oi(id);','{ Ar<int>& a = m_s->m_28; a.pb(21); } { Ar<int>& a = m_s->m_28; a.pb(id); }','{ Sc* const s = m_s; s->oi(21); } { Sc* const s = m_s; s->oi(id); }','{ CK* const c = this; c->o(21); } { CK* const c = this; c->o(id); }']
EN=['st(64, 1, 2); return ix;','m_s->st(64, 1, 2); return ix;','Sc* const s = m_s; s->m_4 += 64; s->m_8 += 1; s->m_12 += 2; return ix;','Sc& s = *m_s; s.m_8 += 1; s.m_4 += 64; s.m_12 += 2; return (int)ix;','return st2(64, 1, 2, ix);','const int r = ix; st(64, 1, 2); return r;']
PB=['m_s->m_16.pb(Hv(t.v));','v0(Hv(t.v));','m_s->m_16.pb(t.v);']
s=s.replace('int f(u8 id, float w);','int f(u8 id, float w); void v0(Hv q) { m_s->m_16.pb(q); } int st2(int a, int b, int c, int r) { st(a, b, c); return r; }').replace('struct Sc {','struct Sc { void st(int a, int b, int c) { m_4 += a; m_8 += b; m_12 += c; }')
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as')
for a,b,c,d in itertools.product(IX,OP,EN,PB):
  J.append((s[:i]+'int CK::f(u8 id, float w) { '+b+' union { V4 v; float r[4]; int i[4]; } t; t.r[3] = 0.0f; t.r[0] = w; t.r[1] = 0.0f; t.r[2] = 0.0f; '+a+' t.r[3] = 0.0f; '+d+' '+c+' }\n'+s[e:],(IX.index(a),OP.index(b),EN.index(c),PB.index(d))))
print(len(J)); R=ev(J,out='hp/jp2',top=5); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:6])
