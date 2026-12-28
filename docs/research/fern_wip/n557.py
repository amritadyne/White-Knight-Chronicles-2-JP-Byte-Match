import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n556 import *
M2={'0':'','1':'static inline u16* mkq(const char* p, u16* z, const Cv_%s& c) { return mk(p, z, c); }\n'%a,'2':'static inline u16* mkq(const char* p, u16* z, Cv_%s c) { return mk(p, z, c); }\n'%a}
C2={'0':'','1':'static inline u16 mcq(char c, u16* z, const Cv_%s& v) { return mcw(c, z, v); }\n'%a}
TB=[B,B.replace('  m_12 = mcw','  { m_12 = mcw').replace('@V);\n}','@V); }\n}'),B.replace('  m_12 = mcw','  { m_12 = mcw').replace('@V); m_14 = mcw','@V); } { m_14 = mcw').replace('@V);\n}','@V); }\n}'),
 B.replace('m_16 = mk(','{ m_16 = mk(').replace(' m_20 = mk(l.gt(), (u16*)0, @V);',' } { m_20 = mk(l.gt(), (u16*)0, @V); }'),
 B.replace('m_12 = mcw(p->a[0], 0, @V);','u16 q12 = mcw(p->a[0], 0, @V); m_12 = q12;'),
 '''void Np_%s::init() {
  const Lc_%s* p = fn_00b90cf0(); ini(p); m_12 = mcw(p->a[0], 0, @V); m_14 = mcw(p->c[0], 0, @V);
}'''%(a,a)]
INL='''  void ini(const Lc_%s* p) { Li_%s l; m_8 = 0; m_16 = 0; m_20 = 0;
  try { m_8 = (u16*)mkc(p->b, (char*)0, mcv()); m_16 = mk(l.gf(), (u16*)0, mcv()); m_20 = mk(l.gt(), (u16*)0, mcv()); } catch (...) { tidy(); throw; } } void init();'''%(a,a)
KS=dict(MKS); 
KS['h']=[(' int n; u16 w;\n  wn = 0; for',' int n; \n  wn = 0; for'),('if ((n = m2w_01032698(&w, p1','{ u16 w; if ((n = m2w_01032698(&w, p1'),('<= 0) break;\n  ++wn;','<= 0) break; }\n  ++wn;')]
KS['i']=[('Mb s1; u32 cnt','u32 cnt'),('  wn = 0; for','  { Mb s1; wn = 0; for'),('break;\n  ++wn;','break; }\n  ++wn;')]
KS['j']=[(' Mb s2;\n  for',' { Mb s2;\n  for'),('break;\n  *p2 = 0; return q;','break;\n  *p2 = 0; } return q;')]
KS['k']=KS['i']+KS['j']
KS['l']=KS['h']+KS['j']
KS['m']=KS['a']+KS['j']
KS['n']=[(' int n; u16 w;',' int n;'),('Mb s1; u32 cnt','u32 cnt'),('  wn = 0; for','  { Mb s1; u16 w; wn = 0; for'),('break;\n  ++wn;','break; }\n  ++wn;')]+KS['j']
KS['o']=[(' int n; u16 w;',' int n;'),('Mb s1; u32 cnt','u32 cnt'),('  wn = 0; for','  { u16 w; Mb s1; wn = 0; for'),('break;\n  ++wn;','break; }\n  ++wn;')]+KS['j']
J=[]
for (kn,k),mn,(m2n,m2),(c2n,c2),(tn,tb) in itertools.product(KS.items(),('1','7','8'),M2.items(),C2.items(),enumerate(TB)):
  y=tb
  if m2: y=y.replace('= mk(','= mkq(')
  if c2: y=y.replace('mcw(','mcq(')
  INI['0']=m2+c2+GR+y; t=src(mn,'0','mcv()').replace(mk,rep(mk,k))
  if tn==5:
    if m2: continue
    g=INI['0'].replace('@V','mcv()'); t=t.replace(GR,'').replace(' void init();',INL).replace('struct Li_',GR+'struct Li_')
  J.append((t,'_'.join((kn,mn,m2n,c2n,str(tn)))))
if __name__=='__main__': print(len(J)); show(J,30)
