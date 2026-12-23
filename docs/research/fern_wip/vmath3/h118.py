from h69 import *
b=open('build/try/ke/00462968.cpp').read(); T={}
for i,j in enumerate(['j >= lo','lo <= j','!(j < lo)','!(lo > j)']):
 for k,li in enumerate(['&M->list[lo]','&M->list[(u32)lo]','(R*)((char*)M->list + lo * 92)','(R*)(lo * 92 + (char*)M->list)','(R*)(lo * 92 + (int)M->list)','&at(lo)']):
  for l,h in enumerate(['int lo = 0; int hi = m->n - 1;','int hi = m->n - 1; int lo = 0;']):
   for p in range(5):
    c=b.replace('j >= lo',j).replace('&M->list[lo]',li)
    if '&M->list[(' in c and k==0: pass
    c=c.replace('int lo = 0; int hi = m->n - 1;',h).replace('extern G* M;','extern G* M;\nstatic inline R& at(int i) { return M->list[i]; }\n'+''.join(f'extern int pad_{z};\n' for z in range(p)))
    T[f'{i}{k}{l}{p}']=c
sv(0x462968,T,5)
