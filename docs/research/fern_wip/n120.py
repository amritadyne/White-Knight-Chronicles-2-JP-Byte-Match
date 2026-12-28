import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00b45e64'; s=rd('sg_00b45ed8').replace('00b45ed8',a).replace('u8 y; int v4; s8 v; int z;','u8 y; int v4; int v8; int z;'); i=s.index('void f_'+a); J=[]
s=s.replace('void f_','static inline u32 pk(u8 a, u8 b, u8 c, u8 d) { return RET; }\nvoid f_',1); i=s.index('void f_'+a)
A,B,C,F='a','(b << 8)','(c << 16)','((d << 12) & 0xff000)'
for p in itertools.permutations([A,B,C,F]):
  for sh in ('%s | %s | %s | %s','(%s | %s) | (%s | %s)'):
    e=sh%p
    for pw in ('pk','raw'):
      if pw=='pk': y=s[:i].replace('RET',e); c='pk(k->b[0], k->b[1], k->b[2], k->b[3])'
      else: y=s[:i].replace('RET','a'); c=re.sub(r'\b[abcd]\b',lambda m:'(k->b[%d] & 0xff)'%'abcd'.index(m[0]) if m[0]=='a' else 'k->b[%d]'%'abcd'.index(m[0]),e).replace('(k->b[1] << 8)','((k->b[1] << 8) & 0xff00)').replace('(k->b[2] << 16)','((k->b[2] << 16) & 0xff0000)')
      J.append((y+'void f_%s(T_%s* t, Cb_%s* c, s8 i, Hv_%s* k) { S_%s* z = (S_%s*)t + i; z += 21; if (k->v == z->v8) return; z->v8 = k->v; c->w(((i & 255) * 32 + 6664) | 0x40000, %s); }\n'%(a,a,a,a,a,a,c),(pw,e)))
sy='_Z10f_%sP10T_%sP11Cb_%saP11Hv_%s'%(a,a,a,a); R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
# -O0
a='00a20eb0'; s=open('src/game/o0/fn_00a21064.c').read().replace('00a21064',a); s=s.replace('fn_00a26670(a1, &l112, a2);','l112.w[0] = a2;'); print(s[-420:]); J=[(s,0)]
x=s.replace('fn_00a26670(a0, &l624, a2);\n    l112.w[0] = a2;','l112.w[0] = a2;\n    fn_00a26670(a0, &l624, a1);'); J.append((x,1))
try:
  R=run(a,'fn_'+a,J,['-O0','-x','c'])
except Exception as e: print(e)
if R[0][0]==0: open(S+'/gm/oz_%s.c'%a,'w').write(J[R[0][2]][0])
# 0101455c
a='0101455c'; t=open('src/perm/auto_010140ec.cpp').read(); b=t[t.index('struct unk_01014320_l {'):t.index('\n}\n',t.index('void fn_01014320('))+3].replace('01014320',a); J=[]
O=['f_31','f_32','f_1c','f_20','f_24','f_28','f_18']
# target: 31=0 32=0 1c 20 24 18 zero; 0(5th slot 013ef4b0) 2c 28 8 c 10 14 4
L={'0':2,'2c':3,'28':4,'8':5,'c':6,'10':1,'14':7,'4':0}
for order in (['0','2c','28','8','c','10','14','4'],['0','2c','28','8','c','14','10','4'],['4','10','14','0','2c','28','8','c'],['0','2c','28','8','c','4','10','14']):
  body='unk_%s_l l; l.f_31 = 0; l.f_32 = 0; l.f_1c = 0; l.f_20 = 0; l.f_24 = 0; l.f_18 = 0; '%a+' '.join('l.f_%s = %s(g_%s_%d);'%(k,'(void*)' if k!='28' else '(u32)',a,L[k]) for k in order)+' l.f_30 = 0; fn_010578d4(a0, &l, 5, 3);'
  h='#include "wkc2.h"\nextern "C" {\nint fn_010578d4(int, void*, int, int);\n'+b[:b.index('extern char')]+''.join('extern char g_%s_%d[];\n'%(a,k) for k in range(8))+'void fn_%s(int a0) { %s }\n}\n'%(a,body)
  J.append((h,order))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
R=run(a,'fn_'+a,J,['-O2'])
