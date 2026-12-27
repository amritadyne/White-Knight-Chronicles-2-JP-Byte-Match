import os,re,glob,sys,bat
S=os.environ['S']
M={l[:8] for l in open('/home/user/land/build/check.log') if ' MATCH ' in l}
done={re.search(r'00\w{6}',f).group(0) for f in glob.glob(S+'/hkok/*.cpp')+glob.glob(S+'/gm/*.cpp') if re.search(r'00\w{6}',f)}
form=re.compile(r'extern (?!const\b|"C")((?:struct )?\w[\w ]*?)(\**)\s*(\w+)((?:\[\w*\])*);')
n=0;hits=0
for f in sorted(glob.glob(S+'/keep/*.cpp')):
    m=re.search(r'_(00\w{6})',f)
    if not m or m.group(1) in M or m.group(1) in done: continue
    a=m.group(1); s=open(f).read().replace('#include "wkc2.h"\n','')
    X=list(form.finditer(s))
    if not X: continue
    def w(sel):
        o=s
        for m in reversed(sel):
            g=m.groups(); o=o[:m.start()]+(f'extern {g[0]}{g[1]} const {g[2]}{g[3]};' if g[1] else f'extern const {g[0]} {g[2]}{g[3]};')+o[m.end():]
        return o
    V=[s,w(X)]+[w([x]) for x in X[:6]]
    try: r,D=bat.score(a,V)
    except Exception as e: print(a,'ERR',str(e)[:60]); continue
    n+=1
    b=min(r[1:]); 
    if b<r[0]:
        print(a,r); hits+=1
        if b==0: open(S+'/gm/cg_%s.cpp'%a,'w').write('#include "wkc2.h"\n'+V[1+r[1:].index(0)])
        else: open(S+'/cgk_%s.txt'%a,'w').write(V[1+r[1:].index(b)])
print(n,hits)
