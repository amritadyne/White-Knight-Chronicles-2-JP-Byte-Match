import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n554 import *
MK0=MK
def rep(t,ps):
  for p,q in ps: assert p in t,(p,t); t=t.replace(p,q)
  return t
mk=re.search(r'static inline u16\* mk\(.*?\n\}\n',WH,re.S).group(0)
MKS={'0':[],'a':[('Mb s1; u32 cnt','u16 w; Mb s1; u32 cnt'),(' int n; u16 w;',' int n;')],'b':[('Mb s1; u32 cnt','u32 cnt'),(' int n; u16 w;',' int n; Mb s1; u16 w;')],'c':[('Mb s1; u32 cnt','u32 cnt'),(' int n; u16 w;',' int n; u16 w; Mb s1;')],'d':[('Mb s1; u32 cnt','Mb s1, s2; u32 cnt'),(' Mb s2;\n','\n')],'e':[(' Mb s2;\n','\n'),('u16* p2 = q;','u16* p2 = q; Mb s2;')],
 'f':[('Mb s1; u32 cnt','u32 cnt'),(' int n; u16 w;',' int n; u16 w; Mb s1, s2;'),(' Mb s2;\n','\n')],'g':[('Mb s1; u32 cnt','Mb s1; u16 w; u32 cnt'),(' int n; u16 w;',' int n;')]}
CVF={'t':'mcv()','c':'l.gv()'}
BO={'0':B}
BO['1']=B.replace('  Li_%s l; const Lc_%s* p = fn_00b90cf0();'%(a,a),'  const Lc_%s* p = fn_00b90cf0(); Li_%s l;'%(a,a))
BO['2']=B.replace('  m_8 = 0; m_16 = 0; m_20 = 0;\n','  m_20 = 0; m_16 = 0; m_8 = 0;\n')
BO['3']=B.replace('  m_8 = 0; m_16 = 0; m_20 = 0;\n','  m_8 = 0; m_16 = 0; m_20 = 0; const Cv_%s v = mcv();\n'%a).replace('@V','v')
MCX={'1':MC['1'],'3':MC['3'],'4':MC['0'].replace('u16 w = 0; Mb s;','Mb s; u16 w = 0; { }'),'5':MC['1'].replace('char c,','const char& c_,').replace('{ Mb s;','{ char c = c_; Mb s;'),'6':MC['1'].replace('&c, 1','(const char*)&c, 1'),'7':MC['1'].replace('char c,','char c_,').replace('{ Mb s;','{ Mb s; char c = c_;'),'8':MC['1'].replace('u16 w = 0;','u16 w = 0; char c = c_;').replace('char c,','char c_,')}
MC.update(MCX)
J=[]
for (kn,k),bn,mn in itertools.product(MKS.items(),BO,MCX):
  INI['0']=GR+BO[bn]; t=src(mn,'0','mcv()').replace(mk,rep(mk,k)); J.append((t,'_'.join((kn,bn,mn))))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/np1.cpp','w').write(J[r[0][2]][0])
