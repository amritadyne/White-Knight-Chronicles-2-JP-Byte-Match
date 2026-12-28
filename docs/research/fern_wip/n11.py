import re,os,sys,collections
S=os.environ['S']
src=open(S+'/'+sys.argv[1]).read(); src=src[:src.index("def g(t)")]
exec(src)
sy=sys.argv[2]
def pat(I): return ' '.join(re.sub(r'stw r0,(\d+)\((r\d+)\)',r'\1',x) for x in I if x.startswith('stw r0,'))
D={}
def g(t):
    q=compf(sy,t[0],t[1],['-O2']); return (pat(q[1]),t[0],bat.sc(T,q[1])) if q!='x' else ('',t[0],9999)
print(pat(T))
for p,k,s in ThreadPool(4).map(g,list(enumerate(fs))):
    if p not in D or s<D[p][1]: D[p]=(k,s,nm[k])
for p,v in sorted(D.items(),key=lambda x:-sum(a==b for a,b in zip(x[0].split(),pat(T).split())))[:8]: print(p,v)
