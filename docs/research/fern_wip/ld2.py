import ld1; from ld1 import *
F.clear()
T='__asm__ volatile ("tw 31,1,1");'
HI={'0':'(id >> 16)','1':'((id >> 16) & 0xffff)','2':'(u16)(id >> 16)'}
G={'a':'u32 h = @; Rg* g = h <= 127 ? &t->r[h] : 0; ','b':'u32 h = @; Rg* g = &t->r[h]; if (h > 127) g = 0; ','c':'Rg* g = t->g2(@); ','d':'Rg* g = t->g3(@); ','e':'Rg* g = t->g4(@); ','f':'Rg* g = t->g5(@); ','g':'Rt* q = t; u32 h = @; Rg* g = 0; if (h <= 127) g = &q->r[h]; ','h':'u16 lo = id; u32 h = @; Rg* g = h <= 127 ? &t->r[h] : 0; '}
C={'a':'if (g->id != (u16)id) '+T,'b':'if (!(g->id == (u16)id)) '+T,'c':'u16 lo2 = id; if (g->id != lo2) '+T}
BD2={'a':BD['a'],'d':BD['d'],'g':BD['g'],'h':'En* e = l->at(i); return cs(e);','i':'if (l->n <= i) return 0; return l->d[i].as2();','j':'if (l->n > i) return cs(l->d + i); return 0;'}
GL['c']='Ls& l0 = g->l; Ls* l = &l0; '
TY2=TY.replace('Rg* get(u32 h2)','Rg* g2(u32 h) { return h <= 127 ? &r[h] : 0; } Rg* g3(u16 h) { return h <= 127 ? &r[h] : 0; } Rg* g4(u32 h) { if (h > 127) return 0; return r + h; } Rg* g5(int h) { return h >= 0 && h <= 127 ? &r[h] : 0; } Rg* get(u32 h2)').replace('Vl* as(int q)','Vl* as2() { return this && k == @ ? &v : 0; } Vl* as(int q)')
for n,a in enumerate(('00b26708','00b2679c','00b26830','00b268c4')):
  for h1 in HI:
   for h in G:
    for cc in C:
     for g in GL:
      for b in BD2:
          if (cc!='a')+(g!='a')+(b!='a')>1: continue
          A_(a,h1+h+cc+g+b,W0+TY2.replace('@',str(n))+CS.replace('@',str(n))+'struct Hd { Rt* t; Vl* f(u32 id, u32 i); };\nVl* Hd::f(u32 id, u32 i) { '+G[h].replace('@',HI[h1])+C[cc]+' '+GL[g]+BD2[b].replace('@',str(n))+' }\n// as ._ZN2Hd1fEjj %s\n'%a)
if __name__=='__main__': main()
