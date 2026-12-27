# pnew.py: every kept ctor source tried as `void f(void* p, args) { new (p) T(args); }`
import os,re,sys,glob,bat,kp
S=os.environ['S']; O=[];L=[]
done={os.path.basename(f)[:8] for f in glob.glob(S+'/hkok/*.cpp')}
for f in sorted(glob.glob(S+'/keep/hj_*.cpp')):
    a=f[-12:-4]
    if a in done or (len(sys.argv)>1 and a not in sys.argv[1:]): continue
    s=open(f).read(); m=re.search(r'// as (\._ZN\S*C[12]E\S*) ',s)
    if not m: continue
    c=re.search(r'(?m)^(\w+)::(\w+)\((.*?)\)\s*(:[^{]*)?\{',s[:m.start()])
    c=[x for x in re.finditer(r'(?m)^(?:[^\n]*?\s)?(\w+)::\1\(([^()]*)\)\s*(:[^{;]*)?\{',s[:m.start()])]
    if not c: L.append(a); continue
    c=c[-1]; T=c[1]; ps=c[2]
    n=[re.split(r'\W+',p.strip())[-1] for p in ps.split(',')] if ps.strip() else []
    # find operator new or add
    body=s[:m.start()]
    k=re.search(r'struct %s\b[^{;]*\{'%T,body)
    if not k: continue
    b2=body[:k.end()]+' static void* operator new(__SIZE_TYPE__, void* q) { return q; }'+body[k.end():]
    r0,D=bat.score(a,[s,]+[b2.replace(T+'::'+T+'(','inline '+T+'::'+T+'(')+'void f(void* p%s) { new (p) %s(%s); }\n// as ._Z1fPv%s %s\n'%(', '+ps if ps.strip() else '',T,', '.join(n),x,a) for x in [re.sub(r'.*?C[12]E(\S*)',r'\1',m[1]).replace('v','',1) if not ps.strip() else re.sub(r'.*?C[12]E(\S*)',r'\1',m[1])]])
    if r0[1]<r0[0] or r0[1]==0: print(a,r0,flush=True)
    O.append((a,r0))
print(len(O),sum(r[1]>900 for a,r in O),[a for a,r in O if r[1]>900][:20],L[:20])
