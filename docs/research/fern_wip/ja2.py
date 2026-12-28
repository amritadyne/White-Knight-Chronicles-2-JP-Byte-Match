from ja1 import *
t=t.replace('int m_4; float m_8,','float m_4; float m_8,').replace('m_4 = 0;','m_4 = 0.0f;').replace('m_34->addr();','s->addr();')
i=t.index('void df() {')+len('void df() {'); j=t.index('}',i); df=t[i:j]
A=dict(re.findall(r'(m_\w+) = ([^;]+);',df))
od=lambda ks:' '.join('m_%s = %s;'%(k,A['m_'+k]) for k in ks.split())+' '
OD=[od('0 28 20 1c 18 14 10 c 8 4 2c 24'),od('0 28 20 24 1c 2c 18 14 10 c 8 4'),od('2c 28 24 20 1c 18 14 10 c 8 4 0'),od('0 4 8 c 10 14 18 1c 2c 20 24 28'),od('28 1c 20 18 14 10 c 8 0 4 2c 24'),od('1c 2c 20 24 0 28 18 14 10 c 8 4'),od('4 8 c 10 14 18 1c 20 24 28 2c 0')]
c0='Mt() { df(); }'
b0=t[t.index('  if (s->m_2c->m_10 == k)'):t.index('  m_18.m_0 = k')]
AR='const Mp* const& M = s->m_2c; '
B=[b0.replace('m_38','a'),b0,b0.replace('const int j = s->m_20[i]; if (j >= 0) { int r = -1, q = i; do { q = s->m_2c->m_4[q]; if (q < 0) break; r = s->m_20[q]; } while (r < 0); m_38[j] = r; }','const int* const v = s->m_20; const int j = v[i]; if (j >= 0) { const s16* const w = s->m_2c->m_4; int r = -1, q = i; do { q = w[q]; if (q < 0) break; r = v[q]; } while (r < 0); m_38[j] = r; }')]
B[0]='  { Ar<s16>& a = m_38;\n'+B[0]+' }\n'; B.append('  { Ar<s16>& a = m_38;\n'+B[2].replace('m_38','a')+' }\n')
B+=[x.replace('do { q = w[q]; if (q < 0) break; r = v[q]; } while (r < 0);','while (r < 0) { q = w[q]; if (q < 0) break; r = v[q]; }') for x in B[2:4]]
B+=['  mk(m_38, s, k);\n']
fn='static inline void mk(Ar<s16>& a, const Sk* s, int k) {\n'+B[2].replace('m_38','a')+'}\n'
t=t.replace('Ob::Ob(',fn+'Ob::Ob(').replace(b0,B[2])
E=re.search(r'  m_18\.m_0 = k;.*\}\n',t).group(0)
EE=['  m_18.m_0 = k; m_18.m_4 = s->m_8; m_18.m_8 = m_38.d; { Ar<M64>& c = m_28; c.ss(k); m_18.up(c.d); } }\n','  m_18.m_0 = k; m_18.m_4 = s->m_8; m_18.m_8 = &m_38[0]; m_28.ss(k); m_18.up(&m_28[0]); }\n','  m_18.st(k, s->m_8, m_38.d); fin(m_28, m_18, k); }\n']
t=t.replace('Pl() : m_c(0) {}','Pl() : m_c(0) {} void st(int n, void* a, const s16* b) { m_0 = n; m_4 = a; m_8 = b; }').replace('Ob::Ob(','static inline void fin(Ar<M64>& c, Pl& p, int k) { c.ss(k); p.up(c.d); }\nOb::Ob(')
SS='m_0.ss(1); m_0[0].df();'
S2=['m_0.ss(1); { Mt* const p = m_0.d; p->df(); }','m_0.rx1(1); m_0.n = 1; m_0[0].df();','{ Ar<Mt>& a = m_0; a.ss(1); a[0].df(); }','m_0.ss(1); *m_0.d = Mt();']
t=t.replace('  void ss(int k) {','  void rx1(int k) { if (cap() < k) rsf(this, k, sizeof(T)); }\n  void ss(int k) {')
AC='Ar() : d(0), n(0), c(0x80000000) {}'; assert AC in t
if __name__=='__main__':
  s=cds('00fc5e80',t,[('df',df,OD),('b',B[2],B[:2]+B[3:]),('e',E,EE),('ss',SS,S2),('ar',AC,['Ar() { d = 0; n = 0; c = 0x80000000; }']),('c0',c0,['Mt() {}'])],secs=95,out='hp/ja2'); show(s,w=170); raw(s,n=0,m=60)
