import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0103235c'; sy='_ZN11Tg_0103235c4initERK11L2_0103235c'
b=open('build/try/sg_0103235c.cpp').read(); Cv='Cv_'+a
m0=re.search(r'struct Cv_0103235c [^\n]*',b).group(0)
CVS={'0':m0,'c':'struct Cv_A { void* a; int b; Cv_A() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } }; static inline Cv_A mcv() { return Cv_A(); }',
'd':'struct Cv_A { void* a; int b; }; static inline Cv_A mcv() { Cv_A c = { (void*)fn_00b95b68(), fn_00b97b68() }; return c; }',
'e':'struct Cv_A { void* a; int b; Cv_A() {} Cv_A(const Cv_A& o) : a(o.a), b(o.b) {} }; static inline Cv_A mcv() { Cv_A c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }',
'f':'struct Cv_A { void* a; int b; }; static inline Cv_A mcv0() { Cv_A c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; } static inline Cv_A mcv() { return mcv0(); }',
'g':'struct Cv_A { void* a; int b; }; static inline Cv_A mcv() { Cv_A c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); Cv_A d = c; return d; }'}
G0='m_20 = l.gv();'
GS={'0':G0,'a':'Cv_A t_ = l.gv(); m_20 = t_;','b':'const Cv_A& t_ = l.gv(); m_20 = t_;','c':'m_20 = mcv();','d':'{ Cv_A t_ = l.gv(); m_20 = t_; }','e':'Cv_A t_ = l.gv(); m_20.a = t_.a; m_20.b = t_.b;'}
T0='try { m_8 = mk(l.ga(), (u16*)0, m_20); m_12 = mk(l.gb(), (u16*)0, m_20); }'; assert T0 in b and G0 in b
TS={'0':T0,'a':'try { m_8 = mk(l.ga(), (u16*)0, m_20); { m_12 = mk(l.gb(), (u16*)0, m_20); } }','b':'try { u16* z_ = 0; m_8 = mk(l.ga(), z_, m_20); m_12 = mk(l.gb(), z_, m_20); }','c':'try { const Cv_A& v = m_20; m_8 = mk(l.ga(), (u16*)0, v); m_12 = mk(l.gb(), (u16*)0, v); }'}
J=[(b.replace(m0,c.replace('_A','_'+a)).replace(G0,g.replace('_A','_'+a)).replace(T0,t.replace('_A','_'+a)),cn+gn+tn) for (cn,c),(gn,g),(tn,t) in itertools.product(CVS.items(),GS.items(),TS.items())]
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:200] if z[0]>9000 else J[z[2]][1]) for z in r][:30]); open(S+'/tg1.cpp','w').write(J[r[0][2]][0])
