"""alt.py: V(addr, [bodies replacing the whole f line], subs=[(old,new)..]) helper"""
import os,re,bat,glob
S=os.environ['S']
def src(a):
    for p in ('/rtok/near_%s.cpp','/keep/hj_%s.cpp'):
        if os.path.exists(S+p%a): return open(S+p%a).read()
def run(a,V,show=900):
    r,D=bat.score(a,V,fl=['-O2']); b=r.index(min(r)); print('==',a,r[:24],'best',b)
    if min(r): bat.show(a,D[b],show)
    open(S+('/gm/u2_%s.cpp' if min(r)==0 else '/keep/hz_%s.cpp')%a,'w').write(V[b])
def fl(s): 
    m=[x for x in re.finditer(r'(?m)^(?!static|extern|struct|#|//)[^\n]*\bf\([^\n]*$',s)][-1]; return m
def bodies(a,L,pre=''):
    s=src(a); m=fl(s); return [s[:m.start()]+pre+x+s[m.end():] for x in L]
