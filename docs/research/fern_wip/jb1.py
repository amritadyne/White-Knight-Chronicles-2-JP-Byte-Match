from hv1 import *; from cds import *; import gmk
t=H()+'''
struct Hv { union { V4 q; float f[4]; struct { float x, y, z, w; }; }; Hv() {} Hv(const Hv& o) : q(o.q) {} Hv(V4 v) : q(v) {} void operator=(const Hv& o) { q = o.q; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } Hv(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } Hv(float a, float b, float c) { x = a; y = b; z = c; w = 0.0f; } };
struct Sc { int a0, m_4, m_8, m_12; Ar<Hv> m_16; Ar<int> m_28; void st(int a, int b, int c) { m_4 += a; m_8 += b; m_12 += c; } };
struct CK { u32 a; Sc* m_s; int f(u8 id, float w); void o(int k) { m_s->m_28.pb(k); } int v(const Hv& q) { const int i = m_s->m_16.n; m_s->m_16.pb(q); return i; } int v2(Hv q) { const int i = m_s->m_16.n; m_s->m_16.pb(q); return i; } int v3(const Hv& q) { Ar<Hv>& a = m_s->m_16; const int i = a.n; a.pb(q); return i; } int v4(const Hv& q) { const int i = m_s->m_16.n; V4 l = q.q; m_s->m_16.pb(l); return i; } void st(int a, int b, int c) { m_s->st(a, b, c); } };
int CK::f(u8 id, float w) { o(21); o(id); Hv r; r.set(w, 0.0f, 0.0f, 0.0f); const int ix = v(r); st(64, 1, 2); return ix; }
// as ._ZN2CK1fEhf 00e7281c
'''
a='Hv r; r.set(w, 0.0f, 0.0f, 0.0f); const int ix = v(r);'
A=[]
for d in ('Hv r; r.set(w, 0.0f, 0.0f, 0.0f);','Hv r(w, 0.0f, 0.0f, 0.0f);','Hv r(w, 0.0f, 0.0f);','Hv r; r.x = w; r.w = 0.0f; r.y = 0.0f; r.z = 0.0f;','Hv r; r.x = w; r.y = r.z = r.w = 0.0f;','Hv r; r.x = w; r.z = r.y = r.w = 0.0f;','Hv r; r.f[0] = w; r.f[3] = 0.0f; r.f[1] = r.f[2] = 0.0f;'):
  for e in ('const int ix = v(r);','const int ix = v2(r);','const int ix = v3(r);','const int ix = v4(r);','const int ix = m_s->m_16.n; m_s->m_16.pb(r);','int ix; { Sc* const s = m_s; ix = s->m_16.n; s->m_16.pb(r); }'): A.append(d+' '+e)
for e in ('v','v2','v3','v4'): A+=['const int ix = %s(Hv(w, 0.0f, 0.0f, 0.0f));'%e,'const int ix = %s(Hv(w, 0.0f, 0.0f));'%e]
pb='void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }'; assert pb in t
PB=['void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n] = t; n++; }','void pb(const T& t) { if (n == cap()) rmf(this, sizeof(T)); d[n++] = t; }','void pb(const T& t) { if (n == cap()) rmf(this, sizeof(T)); d[n] = t; n++; }']
t=t.replace('template <class T> struct Ar','extern "C" void rmf(void*, int) __asm__("fn_00c86620");\ntemplate <class T> struct Ar',1)
sg='u8 id, float w); void'; 
if __name__=='__main__':
  s=cds('00e7281c',t,[('a',a,A),('pb',pb,PB),('st','st(64, 1, 2);',['m_s->st(64, 1, 2);','{ Sc* const s = m_s; s->m_4 += 64; s->m_8 += 1; s->m_12 += 2; }','{ Sc* const s = m_s; s->m_8++; s->m_4 += 64; s->m_12 += 2; }'])],secs=80,out='hp/jb1'); raw(s,n=0,m=50)
