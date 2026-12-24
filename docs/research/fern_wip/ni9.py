import sys,os,itertools,re
import ni8; from ni8 import *
b0=ni8.build
O['dz']=[O['dz'][2],O['dz'][0]]; O['zi']=[O['zi'][1],O['zi'][0]]; O['le']=[O['le'][1],O['le'][0]]
O['ty']=['DD','DT','TD','VV','TT']
O['bs']=['B* p = c0; if (!p) p = c1; if (p) { s.cf = p->b5; } else { s.cf = 16; p = z; }','B* p = c0 ? c0 : c1; if (p) { s.cf = p->b5; } else { s.cf = 16; p = z; }','B* q = c0; if (!q) q = c1; B* p = z; if (q) { p = q; s.cf = q->b5; } else s.cf = 16;','B* q = c0; if (!q) q = c1; if (q) { z = (Dz*)q; s.cf = q->b5; } else s.cf = 16; Dz* p = z;','s.cf = 16; B* q = c0; if (!q) q = c1; B* p = z; if (q) { p = q; s.cf = q->b5; }','B* q = c0; if (!q) q = c1; Dz* p = z; if (q) { p = (Dz*)q; s.cf = q->b5; } else s.cf = 16;','B* q = c0; if (!q) q = c1; s.cf = q ? q->b5 : 16; B* p = q; if (!q) p = z;','B* q = c0; if (!q) q = c1; s.cf = q ? q->b5 : 16; B* p = q ? q : z;','B* q; if (c0) q = c0; else q = c1; if (q) { s.cf = q->b5; } else { s.cf = 16; } B* p = z; if (q) p = q;','B* p = pk(c0, c1); if (p) { s.cf = p->b5; } else { s.cf = 16; p = z; }','B* p = pk(c0, c1); s.cf = 16; B* q = z; if (p) { s.cf = p->b5; q = p; } p = q;']
O['pp']=['a','b']
O['tg']=O['tg']+['PRE']
def build(o):
  t=b0(o)
  dc={'DD':('Cl','Dz'),'DT':('Cl','Tg'),'TD':('Tg','Dz'),'VV':('Tg','Tg'),'TT':('Tg','Tg')}[o['ty']]
  t=t.replace('struct RT {','struct Cl : Tg { u32 k; }; struct Dz : Tg { u32 k; };\ntypedef %s B;\nstatic inline B* pk(%s* a, %s* b) { return a ? a : b; }\nstruct RT {'%('const Tg' if o['ty']=='VV' else 'Tg',dc[0],dc[0]),1).replace('Tg* c[4]; Tg* z;','%s* c[4]; %s* z;'%dc)
  if dc[1]=='Tg': t=t.replace('Dz* p = z','Tg* p = z').replace('(Dz*)','(Tg*)')
  t=t.replace('Tg* z = t->z','%s* z = t->z'%dc[1]).replace('Tg* const z','%s* const z'%dc[1])
  t=re.sub(r'\bTg\* c([0-3\[])',dc[0]+r'* c\1',t); t=t.replace('Tg* p = c[i]',dc[0]+'* p = c[i]')
  if o['pp']=='b': t=t.replace('struct Tg {','struct Tg { ',1).replace('Cl* p = c[i]','Tg* p = c[i]')
  return t
if __name__=='__main__':
  alt('00b8313c','P2RT',build,O,rounds=8,pairs=130)
