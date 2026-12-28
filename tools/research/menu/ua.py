"""ua.py [ADDR...]: 16-byte classes with two u64 members copied one by one -> `u64 a[2]` copied element by element, with and without operator=."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
W=sys.argv[1:] or [f[:-4] for f in os.listdir('build/heron/uk') if f.endswith('.cpp')]
for a in W:
    p='build/heron/uk/%s.cpp'%a
    if os.path.exists('build/try/ti/done/%s.cpp'%a): continue
    t=open(p).read(); m=re.search(r'struct (\w+) \{((?: __vector float \w+;)?) *u64 (\w+), (\w+);',t)
    if not m: continue
    n,x,y=m[1],m[3],m[4]; i=m.start(); d=0
    for j in range(t.index('{',i),len(t)):
        d+=(t[j]=='{')-(t[j]=='}')
        if d==0: break
    k=t.index(';',j)+1; old=t[i:k]; attr=t[j+1:k-1]; body=t[t.index('{',i)+1:j]
    if re.search(r'\bu64 \w+[:;,]',body.replace(m[0].split('{')[1].strip(),'',1)): continue
    rest=t[:i]+'@@'+t[k:]
    if re.search(r'(\.|->)(%s|%s)\b'%(x,y),rest): rest=re.sub(r'(\.|->)%s\b'%x,r'\1a_[0]',rest); rest=re.sub(r'(\.|->)%s\b'%y,r'\1a_[1]',rest)
    b0=sc(t); best=(b0,None)
    for at in dict.fromkeys((attr,'',' __attribute__((aligned(16)))')):
        for cc in (0,1):
            for op in (0,1):
                c='struct %s { u64 a_[2]; %s%s }%s;'%(n,'%s() { } %s(const %s& o) { a_[0] = o.a_[0]; a_[1] = o.a_[1]; }'%(n,n,n) if cc else '',' %s& operator=(const %s& o) { a_[0] = o.a_[0]; a_[1] = o.a_[1]; return *this; }'%(n,n) if op else '',at)
                z=sc(rest.replace('@@',c)); best=min(best,(z,c),key=lambda q:q[0])
    print(a,round(b0,3),'->',round(best[0],3),'EXACT' if best[0]==0 else '',flush=True)
    if best[0]<b0-1e-6:
        u=rest.replace('@@',best[1]); open(p,'w').write(u)
        if best[0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(u)
