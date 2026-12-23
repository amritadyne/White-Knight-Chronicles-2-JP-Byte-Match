from h69 import *
b=open('build/try/ke/s92.cpp').read(); T={}
import re
ms=list(dict.fromkeys(re.findall(r'R\* p = ([^;]+);',b))); print(ms)
V=['&M->list[X]','M->list + X','&(&M->list[0])[X]','&(*&M->list)[X]','&at(X)','(R*)((u32)M->list + X * 92)','(R*)(X * 92 + (u32)M->list)','X + M->list','&X[M->list]','(R*)((char*)M->list + X * 92)','&(M->list + X)[0]','atp(X)','&(M->list[0]) + X','&M->ref(X)','M->ptr(X)','&(*M)[X]']
x0=ms[0]; i0=re.search(r'\b(s|lo)\b',x0)[1]
b=b.replace('extern G* M;','extern G* M;\nstatic inline R* atp(int i) { return &M->list[i]; }').replace('char pf8[4]; int n; };','char pf8[4]; int n; inline R& ref(int i) { return list[i]; } inline R* ptr(int i) { return list + i; } inline R& operator[](int i) { return list[i]; } };')
for k,v in enumerate(V):
    T[str(k)]=b.replace('R* p = '+x0+';','R* p = '+v.replace('X',i0)+';',1)
    T[f'{k}q']=b.replace('R* p = '+x0+'; R* q = p + 1;','R* q = '+v.replace('X',i0+' + 1')+'; R* p = q - 1;',1)
    if i0=='s': T[f'{k}l']=b.replace('int s = lo; R* p = '+x0+';','R* p = '+v.replace('X','lo')+'; int s = lo;',1)
sv(0x462968,T,6)
