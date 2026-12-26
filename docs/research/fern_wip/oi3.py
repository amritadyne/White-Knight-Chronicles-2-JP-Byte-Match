import re,os
S=os.environ['S']; src=open(S+'/oi1.py').read().split("r,o=bat.sweep_('00ad1628',L,700)")[0]; exec(src)
r,D=bat.score('00ad1628',L); seen={}
for i in sorted(range(len(r)),key=lambda i:r[i]):
    if r[i]>9: break
    k='\n'.join(D[i])
    if k not in seen: seen[k]=[i]
    else: seen[k].append(i)
for k,v in seen.items(): print(r[v[0]],len(v),I[v[0]].replace('static inline ','')); bat.show('00ad1628',D[v[0]],420)
