import sys,os,itertools,re
import nj4,nj6; from nj6 import *
z=nj6.P[936]
i=0
for cz in CZ:
 for bd in BD:
  if 'cz(' not in bd and 'sz(' not in bd and cz!=CZ[0]: continue
  for ex in (['bs4(fmt)','bs(fmt)','bs2(fmt)','bs3(fmt)'] if 'BS' in bd else ['bs4(fmt)']):
   for lp in (nj4.O['lp'][0],nj4.O['lp'][3]):
    for cq in nj4.O['cq']:
     for mx in O['mc'][:2]:
      if i==936: print(cz,'|',bd,'|',ex,'|',lp,'|',cq,'|',mx); D0=dict(cz=cz,bd=bd,lp=lp,cq=cq,mc=mx)
      i+=1

E8=['A * B * %d','A * (B * %d)','(B * %d) * A','(A * %d) * B','B * A * %d']
def czs():
  R=[]
  for a in E8:
    for b in (E8[0],E8[2],E8[1]):
      for c in E8:
        x,y,w=a%8,b%16,c%16
        R.append('u32 r = 0; if (f == 134) r = %s; else if (f == 135) r = %s; else if (f == 136) r = %s; return r;'%(x,y,w))
        R.append('u32 r; if (f == 136) r = %s; else if (f == 134) r = %s; else if (f == 135) r = %s; else r = 0; return r;'%(w,x,y))
        R.append('switch (f) { case 134: return %s; case 135: return %s; case 136: return %s; } return 0;'%(x,y,w))
        R.append('u32 r; switch (f) { case 134: r = %s; break; case 135: r = %s; break; case 136: r = %s; break; default: r = 0; } return r;'%(x,y,w))
        R.append('u32 r; if (f == 134) r = %s; else if (f == 135) r = %s; else if (f == 136) r = %s; else r = 0; return r;'%(x,y,w))
        R.append('return f == 134 ? %s : f == 135 ? %s : f == 136 ? %s : 0;'%(x,y,w))
  return R
O2=dict(O); O2['cz']=[D0['cz']]+czs(); O2['bd']=[D0['bd']]+BD; O2['lp']=[D0['lp']]+O['lp']; O2['cq']=[D0['cq']]+O['cq']; O2['mc']=[D0['mc']]+O['mc']
if __name__=='__main__':
  alt('00b76f0c','jjhhb',build,O2,rounds=6,pairs=250)
