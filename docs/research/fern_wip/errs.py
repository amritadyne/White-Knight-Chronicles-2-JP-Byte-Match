# errs.py: compile errors of the lifts of unmatched functions up to MAX bytes that rank.py has no score for
import sys,re,collections; sys.path.insert(0,'tools')
from beam import *
import beam
P._worker_init(); beam._W.update(P._W); F_=load_functions(); S='/tmp/claude-0/s/551377546439/scratchpad/'
have={l.split()[0] for l in open(S+'rk1') if 0<=int(l.split()[2])<900000}; mx=int(sys.argv[1])
L=[int(l[:8],16) for l in open(S+'um.lst')]; L=[a for a in L if F_[a]<=mx and '%08x'%a not in have]
print(len(L)); T={}; no=0; per={}
for a in L[:int(sys.argv[2])]:
    try: vs=beam._lifted(a)[1]
    except Exception as e: vs=None
    if not vs: no+=1; continue
    T[str(a)]=file_text([],vs[0][3],[(a,vs[0][1],vs[0][2])])
print('unlifted',no,'lifted',len(T)); C=collections.Counter(); ex={}
K=list(T)
for i in range(0,len(K),200):
    for k,r in compile_texts({k:T[k] for k in K[i:i+200]},{k:P.flags_at(int(k)) for k in K[i:i+200]}).items():
        if isinstance(r,str):
            m=re.search(r'(?:error|internal compiler error): (.*)',r); e=re.sub(r"'[^']*'|\d+|[0-9a-f]{8}",'X',m.group(1) if m else r[-80:])[:110]; C[e]+=1; ex.setdefault(e,[]).append('%08x'%int(k))
for e,n in C.most_common(14): print(n,e,ex[e][:4])
