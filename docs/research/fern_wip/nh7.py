import sys,os,itertools,re
import nh6; from nh6 import *
z=body(F['00b84464'][360][1])
F.clear()
from mam import main
if len(sys.argv)<2: print(z[-1400:])
P=[]
G1='extern Gz G __asm__("lbl_G"); extern u32 h0 __asm__("lbl_h0");'
assert G1 in z
m0=re.search(r'inline void init\(Cx\* a, u32 i\) \{ (.*?) \} \};',z).group(1)
for nt in ('u32 n;','int n;'):
 for wt in ('u32 w148','int w148'):
  for gt in ('u32','Cx*','int','u8*'):
   for ord_ in ('w140 = a; w148 = i; n = 1; fn_00bc80a0(tab, 255, 28);','w140 = a; w148 = i; rs();','w148 = i; w140 = a; rs();','w148 = i; w140 = a; fn_00bc80a0(tab, 255, 28); n = 1;','n = 1; w140 = a; w148 = i; fn_00bc80a0(tab, 255, 28);','w140 = a; n = 1; w148 = i; fn_00bc80a0(tab, 255, 28);'):
    for ct in ('w140(0), w148(0)','w148(0), w140(0)','w140(0), n(0), w148(0)'):
     for gp in (0,1):
      t=z.replace(m0,ord_+' '+m0[m0.index('fn_00bc8580'):] if 'fn_00bc8580' in m0 else ord_+' d = df0;')
      t=t.replace('u32 n; u32 w148',nt+' '+wt).replace('u32 z[5]; u32 w20;','u32 z[5]; %s w20;'%gt).replace('extern u32 h0','extern %s h0'%gt).replace('w140(0), w148(0)',ct)
      t=t.replace('inline void init','inline void rs() { n = 1; fn_00bc80a0(tab, 255, 28); } inline void init')
      if gp: t=t.replace('G.w20 = h0;','stg(h0);').replace(G1,G1+'\nstatic inline void stg(%s v) { G.w20 = v; }\n'%gt)
      P.append(t)
P=list(dict.fromkeys(P)); print(len(P))
cb='void f(' in z
C('00b84464','PvP2Cx' if cb else 'X',*P)
if not cb: F['00b84464']=[(l,re.sub(r'// as \S+','// as ._ZN1HC1EP2Cx',s)) for l,s in F['00b84464']]
if __name__=='__main__': main()
