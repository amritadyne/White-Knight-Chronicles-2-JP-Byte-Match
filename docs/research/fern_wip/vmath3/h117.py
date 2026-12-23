from h69 import *
b=open('build/try/ke/00462968.cpp').read(); T={}
b=b.replace('if (!stub_0045e48c(M)) return 0;','G* m = M; if (!stub_0045e48c(m)) return 0;')
if 'G* m = M; G* m' in b: b=b.replace('G* m = M; G* m = M;','G* m = M;')
b=b.replace('int hi = M->n - 1','int hi = m->n - 1')
t1='R t; __builtin_memcpy(&t, p, sizeof(R)); __builtin_memcpy(p, q, sizeof(R)); __builtin_memcpy(q, &t, sizeof(R));'; t2=t1.replace(', p,',', X,').replace('(p, q','(X, p').replace('(q, &','(p, &').replace('(X, p','(q, p').replace('X','q')
assert t1 in b and t2 in b,b
SW='static inline void swp(R* x, R* y) { R t; __builtin_memcpy(&t, x, sizeof(R)); __builtin_memcpy(x, y, sizeof(R)); __builtin_memcpy(y, &t, sizeof(R)); }\n'
SA='static inline void swp(R* x, R* y) { R t = *x; *x = *y; *y = t; }\n'
g=b.index('struct G {')
for i in range(6):
  for li in ('&M->list[lo]','(M->list + lo)','(R*)(lo * 92 + (u32)M->list)','&(&M->list[0])[lo]'):
    c=b.replace('&M->list[lo]',li)
    if i==0: pass
    elif i==1: c=(c[:g]+SW+c[g:]).replace(t1,'swp(p, q);').replace(t2,'swp(q, p);')
    elif i==2: c=(c[:g]+SA+c[g:]).replace(t1,'swp(p, q);').replace(t2,'swp(q, p);')
    elif i==3: c=c.replace('int lo = 0;','R t, t_2; int lo = 0;').replace(t1,t1.replace('R t; ','')).replace(t2,t2.replace('R t; ','').replace('&t','&t_2'))
    elif i==4: c=c.replace(t1,'R t = *p; *p = *q; *q = t;').replace(t2,'R t = *q; *q = *p; *p = t;')
    elif i==5: c=c.replace('int lo = 0;','R t; R t_2; int lo = 0;').replace(t1,'t = *p; *p = *q; *q = t;').replace(t2,'t_2 = *q; *q = *p; *p = t_2;')
    for bt in ('u8 sw','bool sw'): T[f'{i}{li[:6]}{li[-4:]}{bt[0]}']=c.replace('u8 sw',bt)
sv(0x462968,T,5)
