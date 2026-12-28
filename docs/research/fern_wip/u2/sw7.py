import sys; sys.argv=['x','1']
import glob; from swd import *; import fr
K=[ast.literal_eval(l) for q in ('00c0018c','00c0102c','00c03730','00c0463c','00c0463cz') if os.path.exists(S+'/b5_%s.txt'%q) for l in open(S+'/b5_%s.txt'%q)] if 0 else []
import ast
for q in ('00c0018c','00c0102c','00c03730','00c0463c','00c0463cz','00c03730z'):
    p=S+'/b5_%s.txt'%q
    if os.path.exists(p): K+=[ast.literal_eval(l)[:17] for l in open(p)]
K=[k if len(k)==17 else k+('-','-') for k in dict.fromkeys(K)]; K=list(dict.fromkeys(K)); print(len(K))
T=bat.target('00bf700c'); f=fr.frq('00bf700c'); PS={}
def g(i):
    s=f(K[i])
    if s is None: return
    r=compf('00bd4e7c',i,s,['-O2'])
    if not isinstance(r,str): PS[i]=(bat.sc(T,r[1]),len(r[1]),r[1][57] if len(r[1])>57 else '')
with ThreadPoolExecutor(4) as ex: list(ex.map(g,range(min(500,len(K)))))
for i in sorted(PS,key=lambda i:PS[i])[:6]: print(PS[i],K[i])
from collections import Counter; print(Counter(v[2] for v in PS.values()).most_common(5))
for i in [i for i in PS if PS[i][2]==T[57]][:6]: print(PS[i],K[i])
