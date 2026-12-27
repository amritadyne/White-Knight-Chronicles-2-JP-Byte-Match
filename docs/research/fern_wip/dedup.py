# dedup.py BODY: when an F(...) line repeats a keyword, keep the last one
import sys,ast,re
p=sys.argv[1]; L=open(p).read().split('\n')
def fix(l):
    m=re.match(r'\s*F\(',l)
    if not m or not l.rstrip().endswith(')') or l.count('(')!=l.count(')') and False: return l
    ks=[(m.start()+1,m.group(1)) for m in re.finditer(r",([A-Za-z_]\w*)=(?=\[|[A-Z])",l)]
    # keep only top-level commas: track quotes/brackets
    top=[];d=0;s=None;i=0
    while i<len(l):
        c=l[i]
        if s:
            if c=='\\': i+=1
            elif c==s: s=None
        elif c in '\'"': s=c
        elif c in '([{': d+=1
        elif c in ')]}': d-=1
        elif c==',' and d==1: top.append(i)
        i+=1
    parts=[];b=l.rstrip(); e=len(b)-1; top.append(e)
    head=b[:top[0]]; segs=[b[top[k]:top[k+1]] for k in range(len(top)-1)]
    seen={}; out=[]
    for sg in reversed(segs):
        m=re.match(r',([A-Za-z_]\w*)=(?!=)',sg)
        if m:
            if m.group(1) in seen: continue
            seen[m.group(1)]=1
        out.append(sg)
    return head+''.join(reversed(out))+')'
open(p,'w').write('\n'.join(fix(l) for l in L))
