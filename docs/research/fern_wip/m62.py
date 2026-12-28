from m60 import *
i=base0.index('a_ = (void*)fn_0002b9a0') if 'a_ = (void*)fn_0002b9a0' in base0 else -1
print(i)
# rebuild the allocation line from scratch
pre=base0[:i]; post=base0[base0.index('if (!a_)',i):]
def n(i): return 'c->n * %d'%SZ[i] if SZ[i]>1 else 'c->n'
F={'d':lambda i:'%s = fn_0002b9a0(K(c->tag), %s, 0); '%(X[i],n(i)),
'k':lambda i:'{ K k(c->tag); %s = fn_0002b9a0(k, %s, 0); } '%(X[i],n(i)),
'n':lambda i:'K k%d(c->tag); %s = fn_0002b9a0(k%d, %s, 0); '%(i,X[i],i,n(i)),
'c':lambda i:'const K& k%d = K(c->tag); %s = fn_0002b9a0(k%d, %s, 0); '%(i,X[i],i,n(i)),
'b':lambda i:'{ %s = fn_0002b9a0(K(c->tag), %s, 0); } '%(X[i],n(i)),
'q':lambda i:'if (!(%s = fn_0002b9a0(K(c->tag), %s, 0))) { destroy(); return 0; } '%(X[i],n(i)),
'x':lambda i:'%s = c->n ? fn_0002b9a0(K(c->tag), %s, 0) : 0; '%(X[i],n(i)),
'h':lambda i:'%s = al(c, %d); '%(X[i],SZ[i])}
N=0;R=[]
for f in F:
  for g in F:
    x=pre+F[f](0)+''.join(F[g](j) for j in range(1,6))+post
    x=x.replace('(void*)','(void*)')
    N+=1; r=compf('fn_'+a,N,x,['-O2'])
    if r!='x': R.append((sum(p==q for p,q in zip(slots(r[1]),slots(T))),bat.sc(T,r[1]),f,g,slots(r[1])))
    else: print(f,g,ERR[-1][-200:])
for r in sorted(R,key=lambda r:-r[0])[:14]: print(r)
