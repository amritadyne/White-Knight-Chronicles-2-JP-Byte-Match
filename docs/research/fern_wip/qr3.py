from qr1 import *
b0={k:v[0] for k,v in o.items()}; b0['I']=o['I'][3105]
M=[]
for inc in ('%s++; ','++%s; ','%s = %s + 1; '):
  inc=inc.replace('%s','t->cnt')
  for c in ('t->cnt > t->mx','t->mx < t->cnt','!(t->mx >= t->cnt)','!(t->cnt <= t->mx)','likely(t->cnt > t->mx)','likely(t->mx < t->cnt)'): M+=[inc+'if (%s) t->mx = t->cnt;'%c]
  M+=[inc+x for x in ('t->mx = mxr(t->mx, t->cnt);','t->mx = mxr(t->cnt, t->mx);','t->mx = t->mx < t->cnt ? t->cnt : t->mx;','t->mx = t->cnt > t->mx ? t->cnt : t->mx;','mxs(&t->mx, t->cnt);')]
for c in ('++t->cnt > t->mx','t->mx < ++t->cnt','!(++t->cnt <= t->mx)','!(t->mx >= ++t->cnt)','likely(++t->cnt > t->mx)','likely(t->mx < ++t->cnt)'): M+=['if (%s) t->mx = t->cnt;'%c,'if (%s) { t->mx = t->cnt; }'%c.replace('t->mx','(u32)t->mx')]
for ty in ('u32','const u32&','int'):
  for i in ('++t->cnt','t->cnt += 1'):
    for c in ('n > t->mx','t->mx < n','likely(n > t->mx)','!(t->mx >= n)'): M.append('{ %s n = %s; if (%s) t->mx = n; }'%(ty,i,c))
L=[g(dict(b0,M=m,E=e,P=p)) for m in M for e in o['E'][:2] for p in o['P'][:1]]
r,D=bat.score('00ad1df4',[x+'\n// as ._Z1f 0' for x in L]); k=sorted(range(len(L)),key=lambda i:r[i])
print([(r[i],M[i//2]) for i in k[:6]]); bat.show('00ad1df4',D[k[0]],1200); add('00ad1df4',[L[i] for i in k[:3]])
open(S+'/keep/z1df4.cpp','w').write(L[k[0]]); 
if r[k[0]]==0: run(60)
sel=[2*M.index(m) for m in ('if (++t->cnt > t->mx) t->mx = t->cnt;','t->cnt++; mxs(&t->mx, t->cnt);','t->cnt++; t->mx = mxr(t->mx, t->cnt);','t->cnt++; if (likely(t->cnt > t->mx)) t->mx = t->cnt;')]
for i in sel: print(M[i//2],r[i]); bat.show('00ad1df4',D[i],500)
