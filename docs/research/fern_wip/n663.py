import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,aisr
os.environ['R']='0,1,1'
import n662; from n662 import *
from aih import aih
def ct(h):
  h=re.sub(r'(  (?:__attribute__\(\(always_inline\)\) )?Bs\([^\n]*\{ )tidy\(\);',r'\1tidyz();',h)
  i=h.index('  void tidy(bool built = false'); j=h.index('\n  }\n',i)+5
  return h[:i]+'  '+AI+h[i+2:j].replace('tidy(','tidyz(')+h[i:]
DTS={'x':DTX,'j':'  ~Bs() { tidy(true); }','k':'  '+AI+'~Bs() { tidy(true); }'}
lo,hi,st=map(int,os.environ.get('R2','500,1100,12').split(','))
J=[]
for l in 'b':
  for ks in os.environ.get('KS','zna,znacp,znacpih,znaecpih,A').split(','):
   for dn,d in DTS.items():
    h=H2.replace(CC,CC.replace('assign(s','assigni(s'))
    h=ct(h); h=aih(h) if ks=='A' else ai(h,ks); h=h.replace(TD,d)
    n632.DT={'0':h}; t,sy=mb(l,'u32','0')
    for p in range(lo,hi,st): J.append((aisr.app(t,(),'',p),'%s%s%s_%d'%(l,ks,dn,p)))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:24]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_01055770.cpp','w').write(J[r[0][2]][0])
