from h69 import *
T={}
b=open('build/try/ke/s_okb.cpp').read(); import re
i0=b.index('do { sw = false;'); i1=b.index('} while (sw);',i0)
sw1='__builtin_memcpy(&t, p, sizeof(R)); __builtin_memcpy(p, q, sizeof(R)); __builtin_memcpy(q, &t, sizeof(R)); sw = true;'; sw2='__builtin_memcpy(&t2, q, sizeof(R)); __builtin_memcpy(q, p, sizeof(R)); __builtin_memcpy(p, &t2, sizeof(R)); sw = true;'
def ch(n,v,k): 
    s='';c=v
    for i in range(k): s+=f'int {n}{i} = {c}; '; c=f'{n}{i}'
    return s,c
for n1,m1,n2,m2,o,wr,L in itertools.product(range(4),range(3),range(4),range(4),(0,1),(0,1),(0,1)):
    s,sv1=ch('s',"lo",n1); e,ev=ch('e','hi',m1); k,kv=ch('k','hi',n2); f,fv=ch('f','lo',m2)
    U=f'{{ {(s+e) if not o else (e+s)}R* p = &M->list[{sv1}]; R* q = p + 1; for (int i = {sv1} + 1; i <= {ev}; i++) {{ if (p->key >= q->key) {{ {sw1} }} p = q; q++; }} }}'
    D=f'{{ {(k+f) if not o else (f+k)}R* p = &M->list[{kv}]; R* q = p - 1; '+(f'for (int j = {kv} - 1; j >= {fv}; j--)' if not L else f'int j = {kv}; while (--j >= {fv})')+f' {{ if (q->key >= p->key) {{ {sw2} }} p = q; q--; }} }}'
    x=b[:i0]+'do { sw = false; '+U+' if (!sw) break; hi--; sw = false; '+D+' lo++; '+b[i1:]
    if wr: x=x.replace('int fn_00462968() {','static inline bool sort_it() {').replace('return 1; }','return 1; }\nint fn_00462968() { return sort_it(); }')
    T[f'{n1}{m1}{n2}{m2}{o}{wr}{L}']=x
T={k:v.replace('noinline)) bool stub','noinline, pure)) bool stub') for k,v in T.items()}
r=[];K=list(T)
for i in range(0,len(K),240): r+=E3(0x462968,{k:T[k] for k in K[i:i+240]})
r.sort(); print(len(r),[(x[0],x[1]) for x in r[:10]]); open('build/try/ke/sp_ch.cpp','w').write(T[r[0][1]])
