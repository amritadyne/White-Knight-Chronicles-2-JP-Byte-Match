import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
s=open('src/game/u1_00acb738.cpp').read().split('// as')[0].replace('00acb738','00acb620'); J=[]
for h in ('hd = (B_00acb620*)((u32)this + 20);','hd = &b0;'):
 for q in ('sg.al, 0x101c0000','r.al, 0x101c0000'):
  for al in (0,1,2):
   for v in ('v = (E_00acb620*)inl; b = (E_00acb620*)inl; cap = 4; n = 0;','cap = 4; n = 0; v = (E_00acb620*)inl; b = (E_00acb620*)inl;','n = 0; cap = 4; v = b = (E_00acb620*)inl;','v = (E_00acb620*)(u32)inl; b = v; cap = 4; n = 0;'):
    x=s.replace('hd = (B_00acb620*)((u32)this + 20);',h).replace('sg.al, 0x101c0000',q).replace('v = (E_00acb620*)inl; b = (E_00acb620*)inl; cap = 4; n = 0;',v)
    if al==1: x=x.replace('E_00acb620* v; u8 inl[2128]; E_00acb620* b;','u8* v; u8 inl[2128]; u8* b;').replace('(E_00acb620*)','')
    if al==2: x=x.replace('u32 cap; u32 used;','int cap; int used;').replace('u32 cap; u32 n;','int cap; int n;')
    J.append((x,(h,q,al,v)))
sy='_ZN10T_00acb620C2EPv'
R=run('00acb620',sy,J,['-O2']); keep('00acb620',sy,'u2',R,J)
