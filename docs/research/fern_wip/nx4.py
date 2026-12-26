import re,itertools,os,sys; from ng5 import *
from par import par
from stl import stf
F.clear()
z='#include "wkc2.h"\n'
VO='struct Ob { '+' '.join('virtual int v%d(int);'%i if i==2 else 'virtual void v%d();'%i for i in range(20))+' };\n'
HD='struct Hd { u16 i, g; };\n'
TB='struct Tb { %s; Ob* o[8]; u16 g[8]; %s };\n'
E=[]
# 56d4 lookup
dflt='extern Ob* %s __asm__("lbl_NUL");\n'
P53=stf('bool','fn_00ae53d8',['void*','const void*'])
for g in ('struct NU { u32 vt; u32 n4; u32 n8; }; NU nu __asm__("lbl_NU");\n',):
  for r in ('*','&'):
    for b in ('if (fn_00ae53d8(t, h)) return X(Ob*)t->o[h->i]; return Y;','return fn_00ae53d8(t, h) ? X(Ob*)t->o[h->i] : Y;','if (!fn_00ae53d8(t, h)) return Y; return X(Ob*)t->o[h->i];'):
      y='(Ob*)&nu.n4' if r=='*' else '*(Ob*)&nu.n4'
      C('00ae56d4','P2TbPK2Hd',z+g+VO+HD+TB%('u32 vt','')+P53+'Ob%s f(Tb* t, const Hd* h) { %s }'%(r,b.replace('X','' if r=='*' else '*').replace('Y',y)))
for b in ('for (int i = 0; i < 8; i++) if (t->o[i]) t->o[i]->v15();','for (int i = 0; i < 8; i++) { Ob* o = t->o[i]; if (o) o->v15(); }','for (u32 i = 0; i < 8; i++) if (t->o[i]) t->o[i]->v15();'):
    C('00ae5750','P2Tb',z+VO+HD+TB%('u32 vt','')+'void f(Tb* t) { %s }'%b)
DL='struct Db { virtual ~Db(); };\n'
for i_ in ('int','u32'):
 for b in ('if (t->o[i]) { delete t->o[i]; t->o[i] = 0; t->g[i] = 0; }','if (t->o[i] != 0) { delete t->o[i]; t->o[i] = 0; t->g[i] = 0; }','Db* o = t->o[i]; if (o) { delete o; t->o[i] = 0; t->g[i] = 0; }'):
    C('00ae562c','P2Tb',z+DL+(TB%('u32 vt','')).replace('Ob*','Db*')+'void f(Tb* t) { for (%s i = 0; i < 8; i++) { %s } }'%(i_,b))
for b in ('if (fn_00ae53d8(t, h)) { delete t->o[h->i]; t->o[h->i] = 0; t->g[h->i] = 0; }','if (!fn_00ae53d8(t, h)) return; delete t->o[h->i]; t->o[h->i] = 0; t->g[h->i] = 0;'):
  for hh in ('const Hd* h','Hd* h'):
    C('00ae557c','P2TbP'+('K' if 'const' in hh else '')+'2Hd',z+DL+HD+(TB%('u32 vt','')).replace('Ob*','Db*')+P53+'void f(Tb* t, %s) { %s }'%(hh,b))
P82=stf('Ob*','fn_00ae582c',[]).replace(' : ); stub',' ); stub').replace(': "=r"(r) : ',': "=r"(r)')
if __name__=="__main__":
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],15); print([(x[0],x[2][-7:-4]) for x in r][:12])
