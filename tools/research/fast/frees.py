# frees.py [dir]: SSA names released and created by each tree pass
import os,re,sys
d=os.environ['S']+'/dmp/'+(sys.argv[1] if len(sys.argv)>1 else 'd')
P=None
for f in sorted(os.listdir(d),key=lambda f:int(re.search(r'\.t(\d+)\.',f)[1]) if '.t' in f else 0):
    if '.t' not in f: continue
    k=f.split('.')[-1]; n=int(re.search(r'\.t(\d+)\.',f)[1])
    if n<26 or n>66: continue
    s=open(d+'/'+f).read(); N={}
    for m in re.finditer(r'^\s*(?:# )?([\w.]+?)_(\d+) = |<([\w.]+?)_(\d+)\(|V_\w+ <([\w.]+?)_(\d+)',s,re.M):
        a=m[1] or m[3] or m[5]; v=int(m[2] or m[4] or m[6]); N[v]=a
    defs={int(m[2]):m[1] for m in re.finditer(r'^\s*(?:# )?([\w.]+?)_(\d+) = ',s,re.M)}
    if P is not None:
        fr=[v for v in P if v not in defs]; nw=[v for v in defs if v not in P or P[v]!=defs[v]]
        if fr or nw: print(k,'freed',' '.join('%s_%d'%(P[v],v) for v in sorted(fr))[:700],'| new',' '.join('%s_%d'%(defs[v],v) for v in sorted(nw))[:700])
    P=defs
