import os,sys; from clm import *
src=open(S+'/u2/qg6.py').read(); pre=src.split("pre='''")[1].split("'''")[0]
st=['m_80 = (vector float)(0);','m_64 = (vector float){0, 0, 0, 1};','m_48 = (vector float){1, 1, 1, 0};','m_24 = -1;','m_28 = 1;','m_32 = 0;','m_36 = 0;']
st0='M4* z = &m_160; Pt* t = &m_16; '
rows=['z->r[0] = (vector float){1, 0, 0, 0};','z->r[1] = (vector float){0, 1, 0, 0};','z->r[2] = (vector float){0, 0, 1, 0};','z->r[3] = (vector float){0, 0, 0, 1};']
v=int(sys.argv[1])
p=pre.replace('@@',st0+'@@')
if v==1: p=p.replace('vector float m_48, m_64, m_80;','struct Tr { vector float s, r, t; } m_48;')
if v==2: p=p.replace('Pt m_16; int m_24, m_28, m_32, m_36;','Pt m_16; int m_24; u32 m_28, m_32; void* m_36;')
s=['t->a = 0;','t->b = 0;']+st+rows
if v==1: s=[x.replace('m_80 =','m_48.t =').replace('m_64 =','m_48.r =').replace('m_48 =','m_48.s =') for x in s]
b,z=climb('00b0d5a0',p,s,9,seed=v)
open(S+('/keep/hx_00b0d5a0_%d.cpp'%v if b else '/gm/x3_00b0d5a0.cpp'),'w').write(z)
