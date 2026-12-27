import re,os,sys
from gg import *
x=g('00d522b0')
G='m_8->a = b.a; m_8->b = b.b; m_8->c = b.c; m_8->d = b.d; '
x=opt(x,'ge',['const int n = s.n; const float* v = s.v; return go(v, n, b);','const float* v = s.v; *m_8 = b; return fn_00d45638(m_8, v, s.n, 0, 0);','*m_8 = b; return fn_00d45638(m_8, s.v, s.n, 0, 0);','const Sv& t = s; return go(t.v, t.n, b);','const Sv* t = &s; return go(t->v, t->n, b);','return go2(s, b);'])
x=x.replace('int rc(const Sv& s, const Bi& b);','int go2(const Sv& s, const Bi& b) { return go(s.v, s.n, b); } int rc(const Sv& s, const Bi& b);')
x=x.replace('const Bi& b) { if (s.st != 16) {','const Bi& b) { @{pre} if (s.st != 16) {').replace('const Bi& b) { @{iv}','const Bi& b) { @{pre} @{iv}')
x=x[:-1]+",pre=['','const Sv& s2 = s;'])"
print(x)
y=x.replace("'00d522b0','._ZN2Q02rcERK2SvRK2Bi'","'00d512d0','._ZN2Q02rtERK2SvRK2MtRK2Bi'").replace('int rc(const Sv& s, const Bi& b)','int rt(const Sv& s, const Mt& t, const Bi& b)').replace('int Q0::rc(const Sv& s, const Bi& b)','int Q0::rt(const Sv& s, const Mt& t, const Bi& b)').replace('int go(const void* v, int n, const Bi& b) { *m_8 = b; return fn_00d45638(m_8, v, n, 0, 0); }','int go(const void* v, int n, const Mt& t, const Bi& b) { *m_8 = b; @{mt} return fn_00d45638(m_8, v, n, 1, 0); }').replace('struct Bi {','struct Mt { u32 z[48]; hkV m_192; }; struct M8 { u32 z[48]; hkV m_192; void st(const hkV& v) { m_192 = v; } }; struct Bi {').replace(', b)',', t, b)').replace('int go2(const Sv& s, const Bi& b)','int go2(const Sv& s, const Mt& t, const Bi& b)').replace('*m_8 = b; return fn_00d45638(m_8, v, s.n, 0, 0);','return go(v, s.n, t, b);').replace('*m_8 = b; return fn_00d45638(m_8, s.v, s.n, 0, 0);','return go(s.v, s.n, t, b);').replace('return fn_00d45638((*m_8 = b, m_8), s.v, s.n, 0, 0);','return go(s.v, s.n, t, b);').replace('const Sv* t = &s; return go(t->v, t->n, t, b);','const Sv* k = &s; return go(k->v, k->n, t, b);').replace('const Sv& t = s; return go(t.v, t.n, t, b);','const Sv& k = s; return go(k.v, k.n, t, b);')
print(y[:-1]+",mt=['((M8*)m_8)->m_192 = t.m_192;','((M8*)m_8)->st(t.m_192);','const hkV w = t.m_192; ((M8*)m_8)->m_192 = w;','lvx_(t, m_8);'])".replace(",'lvx_(t, m_8);'",",'vec_st(vec_ld(192, (const float*)&t), 192, (float*)m_8);'"))
x=g('00cca938')
x=x.replace("for (int i = 0; i < m_48.n; i++) { @{b} } @{e} }","@{ax} for (int i = 0; i < a.n; i++) { @{b} } @{e} }")
x=opt(x,'b',['delete a[i];']); x=opt(x,'e',['a.n = 0;','a.cl();'])
print(x[:-1]+",ax=['Ax& a = m_48;'])")
