import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n565 import *
base=lambda cn,ctn,zi: mkt(cn,ctn,'0',M4[0],zi,1,'@W')
CALL='m_16 = mk(l.gf(), (u16*)0, @W); m_20 = mk(l.gt(), (u16*)0, @W);'
A=lambda s:s.replace('_A','_'+a)
KV={'t':CALL,
'n':A('{ const Cv_A& v = @W; m_16 = mk(l.gf(), (u16*)0, v); } { const Cv_A& v = @W; m_20 = mk(l.gt(), (u16*)0, v); }'),
'x':'m_16 = mkx(l.gf(), (u16*)0, @W); m_20 = mkx(l.gt(), (u16*)0, @W);',
'y':'m_16 = mky(l.gf()); m_20 = mky(l.gt());','z':'m_16 = mkz(l.gf()); m_20 = mkz(l.gt());','w':'m_16 = mkw(l.gf(), l); m_20 = mkw(l.gt(), l);',
'p':'const char* s1 = l.gf(); m_16 = mk(s1, (u16*)0, @W); const char* s2 = l.gt(); m_20 = mk(s2, (u16*)0, @W);'}
HX=A('''static inline u16* mkx(const char* p, u16* z, const Cv_A& c) { return mk(p, z, c); }
static inline u16* mky(const char* p) { return mk(p, (u16*)0, mcv()); }
static inline u16* mkz(const char* p) { Cv_A c = mcv(); return mk(p, (u16*)0, c); }
''')
HW=A('static inline u16* mkw(const char* p, const Li_A& l) { return mk(p, (u16*)0, l.gv()); }\nstruct Np_A :')
J=[]
for cn,ctn,(kn,k),w,sw in itertools.product(CV2,CT,KV.items(),('mcv()','l.gv()'),(0,1)):
  t=base(cn,ctn,0); assert CALL in t
  t=t.replace(CALL,k).replace('@W',w).replace('static inline u16 mcw(',HX+'static inline u16 mcw(').replace(A('struct Np_A :'),HW)
  if sw: t=t.replace(A('const Lc_A* p = l.gl(); m_8'),A('const Lc_A* p = fn_00b90cf0(); m_8'))
  J.append((t,cn+ctn+kn+w[0]+str(sw)))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/npc.cpp','w').write(J[r[0][2]][0])
