import sys,os,itertools,re
import nj7; from nj7 import *
O3=dict(O2); O3['es']=[O['es'][1]]; O3['mc']=[O['mc'][1]]+O['mc']
if __name__=='__main__':
  O4={'cz':[D0['cz']]+czs()}
  dd={k:v[0] for k,v in O3.items()}
  O4['cz']+=['u32 a = A; u32 b = B; return a * b * bs4(f);','u32 e = bs4(f); return A * B * e;','u32 e = bs4(f); return A * (B * e);','return bs4(f) * A * B;','return bs4(f) * (A * B);','return A * bs4(f) * B;','return (B * bs4(f)) * A;','return bs(f) * A * B;','return bs2(f) * A * B;','u32 e = bs4(f); return (B * e) * A;','return A * (B * (f == 134 ? 8 : 16));']
  for t in ('f == 134 ? 8 : f == 135 ? 16 : f == 136 ? 16 : 0','f == 134 ? 8u : f == 135 ? 16u : f == 136 ? 16u : 0u','f == 136 ? 16 : f == 135 ? 16 : f == 134 ? 8 : 0','f == 135 ? 16 : f == 134 ? 8 : f == 136 ? 16 : 0'):
    for e in ('A * B * (%s)','A * (B * (%s))','(%s) * A * B','B * A * (%s)','B * (%s) * A','A * (%s) * B'): O4['cz'].append('return '+e%t+';')
  O4['bd']=[D0['bd']]+BD
  O4['nc']=['k * (w * h)','w * h * k','k * w * h']
  def b2(o):
    s=build(dict(dd,**{k:v for k,v in o.items() if k in('cz','bd')})); return s.replace('k * (w * h)',o['nc'])
  alt('00b76f0c','jjhhb',b2,O4,rounds=4,pairs=250)
