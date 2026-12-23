from h69 import *
T={}
b=open('build/try/ke/s_best.cpp').read(); import re
i0=b.index('do { sw = false;'); i1=b.index('} while (sw);',i0)
sw1='__builtin_memcpy(&t, p, sizeof(R)); __builtin_memcpy(p, q, sizeof(R)); __builtin_memcpy(q, &t, sizeof(R)); sw = true;'; sw2='__builtin_memcpy(&t2, q, sizeof(R)); __builtin_memcpy(q, p, sizeof(R)); __builtin_memcpy(p, &t2, sizeof(R)); sw = true;'
Us=[]
for d,p,i,e in (('','lo','lo','hi'),('int s = lo; ','s','s','hi'),('int s = lo; ','s','lo','hi'),('int s = lo; ','lo','s','hi'),('int e = hi; ','lo','lo','e'),('int s = lo; int e = hi; ','s','s','e'),('int e = hi; int s = lo; ','s','s','e'),('int s = lo; int e = hi; ','s','lo','e'),('int s = lo; int e = hi; ','lo','s','e')):
  for lp in (f'for (int i = {i} + 1; i <= {e}; i++)',f'for (int i = {i} + 1; {e} >= i; i++)',f'int i = {i} + 1; for (; i <= {e}; i++)',f'int i = {i}; while (++i <= {e})'):
    for pre in ('',):
      Us.append(f'{{ {d}R* p = &M->list[{p}]; R* q = p + 1; {lp} {{ if (p->key >= q->key) {{ {sw1} }} p = q; q++; }} }}')
  if d and p!='lo': Us.append(f'{{ {d}s = s + 1; R* q = &M->list[s]; R* p = q - 1; for (; s <= {e}; s++) {{ if (p->key >= q->key) {{ {sw1} }} p = q; q++; }} }}')
Ds=[]
for d,p,i,e in (('','hi','hi','lo'),('int s = hi; ','s','s','lo'),('int s = hi; ','hi','s','lo'),('int e = lo; ','hi','hi','e'),('int e = lo; int s = hi; ','s','s','e'),('int s = hi; int e = lo; ','s','s','e'),('int s = hi; int e = lo; ','hi','s','e')):
  for lp in (f'for (int j = {i} - 1; j >= {e}; j--)',f'for (int j = {i} - 1; {e} <= j; j--)',f'int j = {i}; while (--j >= {e})'):
      Ds.append(f'{{ {d}R* p = &M->list[{p}]; R* q = p - 1; {lp} {{ if (q->key >= p->key) {{ {sw2} }} p = q; q--; }} }}')
for (u,U),(d,D) in itertools.product(enumerate(Us),enumerate(Ds)):
    T[f'{u}_{d}']=b[:i0]+'do { sw = false; '+U+' if (!sw) break; hi--; sw = false; '+D+' lo++; '+b[i1:]
T={k:v.replace('noinline)) bool stub','noinline, pure)) bool stub') for k,v in T.items()}
r=[];K=list(T)
for i in range(0,len(K),240): r+=E3(0x462968,{k:T[k] for k in K[i:i+240]})
r.sort(); print(len(r),[(x[0],x[1]) for x in r[:10]]); open('build/try/ke/sp_fn.cpp','w').write(T[r[0][1]])
