from ij1 import *
b=open(S+'/hp/ij3.cpp').read()
SW='struct Sw { V4 c0, c1, r0, r1, cl; Sw(const Sw& o) { __builtin_memcpy(this, &o, 80); } };'; assert SW in b
SWs=['struct Sw { V4 c0, c1, r0, r1, cl; };','struct Sw { hkV c0, c1; hkV r0, r1, cl; };','struct Sw { V4 c0, c1, r0, r1; V4 cl; Sw() {} };']
FN=re.search(r'  Fn fn\(.*?\n',b).group(0); NA=re.search(r'CA\* na\(.*?\} \};',b).group(0)
FNs=['  Fn fn(int a, int b, bool p) const { return m_f[p ? m_b[a][b] : m_a[a][b]].f; } };\n','  Fn fn(int a, int b, bool p) const { int k; if (p) k = m_b[a][b]; else k = m_a[a][b]; return m_f[k].f; } };\n','  Fn fn(int a, int b, int p) const { int k; if (!p) k = m_a[a][b]; else k = m_b[a][b]; return m_f[k].f; } };\n','  Fn fn(int a, int b, int p) const { return p ? f1(a, b) : f0(a, b); } int k0(int a, int b) const { return m_a[a][b]; } int k1(int a, int b) const { return m_b[a][b]; } Fn f0(int a, int b) const { return m_f[k0(a, b)].f; } Fn f1(int a, int b) const { return m_f[k1(a, b)].f; } };\n','  Fn fn(int a, int b, int p) const { const u8* q = p ? &m_b[a][b] : &m_a[a][b]; return m_f[*q].f; } };\n','  Fn fn(int a, int b, int p) const { const u8 (*q)[32] = p ? m_b : m_a; return m_f[q[a][b]].f; } };\n']
NAs=['CA* na(const Cd& a, const Cd& b, Mg* m) const { const int ta = a.m_s->m_c; const int tb = b.m_s->m_c; Fn f = m_d->fn(ta, tb, m_pr != 0); return f(a, b, *this, m); } };','CA* na(const Cd& a, const Cd& b, Mg* m) const { return m_d->na_(a, b, *this, m); } };','CA* na(const Cd& a, const Cd& b, Mg* m) const { const Di* const d = m_d; return d->fn(a.m_s->m_c, b.m_s->m_c, m_pr)(a, b, *this, m); } };']
bod=re.search(r'const Mo\* const m = a.mo\(\);.*?v\.q\);\n',b,re.S).group(0); print(bod)
W3='const Mo* const m = a.mo(); const V4 %s;\n'
cu={'t':'m->t.t.q','0':'m->s.c0','1':'m->s.c1'}; dst={'t':'ms.t.t.q','0':'ms.s.c0','1':'ms.s.c1'}
B=[]
for o in itertools.permutations('t01'):
  for o2 in itertools.permutations('t01'):
    B.append('const Mo* const m = a.mo(); const V4 '+', '.join('x%s = vec_add(%s, v.q)'%(k,cu[k]) for k in o)+'; '+' '.join('%s = x%s;'%(dst[k],k) for k in o2)+'\n')
  B.append('const Mo* const m = a.mo(); '+' '.join('%s = vec_add(%s, v.q);'%(dst[k],cu[k]) for k in o)+'\n')
  B.append(' '.join('%s = vec_add(%s, v.q);'%(dst[k],cu[k].replace('m->','a.mo()->')) for k in o)+'\n')
import itertools
def fixd(x): return x
b=b.replace('((hkV&)ms.s.c0).q','ms.s.c0').replace('((hkV&)ms.s.c1).q','ms.s.c1'); bod=bod.replace('((hkV&)ms.s.c0).q','ms.s.c0').replace('((hkV&)ms.s.c1).q','ms.s.c1')
rt=re.search(r'static inline void rot.*?\n',b).group(0)
RTs=['static inline void rot(hkV& o, const Tr& t, const hkV& v) { const V4 z = {0,0,0,0}; const V4 x = vec_splat(v.q, 0), y = vec_splat(v.q, 1), w = vec_splat(v.q, 2); V4 r = vec_madd(x, t.g(0).q, z); r = vec_madd(y, t.g(1).q, r); o.q = vec_madd(w, t.g(2).q, r); }\n','static inline void rot(hkV& o, const Tr& t, const hkV& v) { const V4 z = {0,0,0,0}; const V4 x = vec_splat(v.q, 0), y = vec_splat(v.q, 1), w = vec_splat(v.q, 2); o.q = vec_madd(w, t.g(2).q, vec_madd(y, t.g(1).q, vec_madd(x, t.g(0).q, z))); }\n']
RTs+=[x.replace('t.g(0)','t.c0') for x in [rt]+RTs]
dic=lambda x:x
if __name__=='__main__':
  b=b.replace('Mo(const Mo& o) :','Mo(const Mo& o) :'); s=cds('00dc2200',b,[('sw',SW,SWs[:1]+SWs[2:]),('fn',FN,FNs),('na',NA,[NAs[0],NAs[2]]),('bod',bod,B),('rt',rt,RTs)],secs=90,out='hp/ij4'); show(s,w=170); raw(s,n=0,m=50)
