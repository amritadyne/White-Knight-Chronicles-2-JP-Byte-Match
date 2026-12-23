from h69 import *
import re
T={}
b=open('build/try/ke/s_h.cpp').read().replace('noinline)) bool stub','noinline, pure)) bool stub'); h='G* m = M; bool ret = false; if (stub_0045e48c(m)) { '; assert h in b
i0=b.index('do { sw = false;'); i1=b.index('} while (sw);',i0); 
H=['G* m = M; RT ret = 0; if (OK) { ','G* m = M; RT ret; bool ok = CALL; ret = 0; if (ok) { ','G* m = M; bool ok = CALL; RT ret = 0; if (ok) { ','RT ret = 0; G* m = M; if (OK) { ','G* m = M; if (!OK) return 0; ','G* m = M; if (!OK) return 0; { ']
sw1='__builtin_memcpy(&t, p, sizeof(R)); __builtin_memcpy(p, q, sizeof(R)); __builtin_memcpy(q, &t, sizeof(R)); sw = true;'; sw2='__builtin_memcpy(&t2, q, sizeof(R)); __builtin_memcpy(q, p, sizeof(R)); __builtin_memcpy(p, &t2, sizeof(R)); sw = true;'
Us=[]
for d,p,i,e in (('','lo','lo','hi'),('int s = lo; ','s','s','hi'),('int s = lo; ','s','lo','hi'),('int s = lo; ','lo','s','hi'),('int e = hi; ','lo','lo','e'),('int s = lo; int e = hi; ','s','s','e')):
  for lp in (f'for (int i = {i} + 1; i <= {e}; i++)',f'for (int i = {i} + 1; {e} >= i; i++)'):
      Us.append(f'{{ {d}R* p = &M->list[{p}]; R* q = p + 1; {lp} {{ if (p->key >= q->key) {{ {sw1} }} p = q; q++; }} }}')
Ds=[]
for d,p,i,e in (('','hi','hi','lo'),('int s = hi; ','s','s','lo'),('int e = lo; ','hi','hi','e'),('int e = lo; int s = hi; ','s','s','e')):
  for lp in (f'for (int j = {i} - 1; j >= {e}; j--)',f'int j = {i}; while (--j >= {e})'):
      Ds.append(f'{{ {d}R* p = &M->list[{p}]; R* q = p - 1; {lp} {{ if (q->key >= p->key) {{ {sw2} }} p = q; q--; }} }}')
for (k,x),rt,(u,U),(d,D),dc in itertools.product(enumerate(H),('bool','u8','int'),enumerate(Us),enumerate(Ds),(0,1)):
    if k>=4 and rt!='bool': continue
    c='stub_0045e48c(m)'
    y=x.replace('OK',c).replace('CALL',c).replace('RT',rt)
    z=b[:i0]+'do { sw = false; '+U+' if (!sw) break; hi--; sw = false; '+D+' lo++; '+b[i1:]
    z=z.replace(h,y)
    if k>=4: z=z.replace('ret = true; } return ret;','return 1;'+(' }' if k==5 else ''))
    else: z=z.replace('ret = true;','ret = 1;')
    if dc: z=z.replace('int lo = 0; int hi = m->n - 1;','int hi = m->n - 1; int lo = 0;')
    T[f'{k}{rt[0]}_{u}_{d}_{dc}']=z
r=[];K=list(T)
for i in range(0,len(K),240): r+=E3(0x462968,{k:T[k] for k in K[i:i+240]})
r.sort(); print(len(r),[(x[0],x[1]) for x in r[:10]]); open('build/try/ke/s_k.cpp','w').write(T[r[0][1]])
