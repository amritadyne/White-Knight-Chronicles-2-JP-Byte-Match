# thr.py LO HI [MAX]: near-misses again with throw() on the callees (none, each, all, library only, own only); zero -> gm/, better -> keep/th_
import os,sys,re,glob,bat,itertools
S=os.environ['S']; lo,hi=int(sys.argv[1],16),int(sys.argv[2],16); MX=int(sys.argv[3]) if len(sys.argv)>3 else 60
have=set(open(S+'/m_now.txt').read().split())|{g[-12:-4] for g in glob.glob(S+'/gm/*.cpp')}
fs={}
for f in glob.glob(S+'/best/*.cpp')+glob.glob(S+'/tym/p*_*.cpp')+glob.glob(S+'/keep/*.cpp'):
    a=f[-12:-4]
    if not re.fullmatch('[0-9a-f]{8}',a): continue
    if lo<=int(a,16)<hi and a not in have: fs.setdefault(a,[]).append(f)
D=re.compile(r'((?:fn|stub)_([0-9a-f]{8})\([^(){};]*(?:\([^()]*\)[^(){};]*)*\))(?=\s*;)')
def decls(s):
    r={}
    for ln in s.split('\n'):
        if 'extern "C"' not in ln: continue
        for m in D.finditer(ln):
            if re.search(r'[\w*&]\s*\**$',ln[:m.start()]) and not re.search(r'(return|=|\()\s*$',ln[:m.start()]): r[m[1]]=int(m[2],16)
    return r
for a in sorted(fs):
    cand=[]
    for f in fs[a]:
        s=open(f).read()
        if decls(s): cand.append(s)
    if not cand: continue
    out=None
    for fl,pre in ((['-O2'],'u2'),(['-O3'],'o3')):
        r,_=bat.score(a,cand[:30],fl=fl); m=min(r)
        if out is None or m<out[0]: out=(m,fl,pre,cand[r.index(m)])
    m0,fl,pre,s=out
    if m0>MX: continue
    d=decls(s); ks=list(d); V=[]
    sets=[{k} for k in ks]+[set(ks)]+[set(ks)-{k} for k in ks]+[{k for k in ks if d[k]>=0xb8b000}]+[{k for k in ks if d[k]<0xb8b000}]+[set(c) for c in itertools.combinations(ks,2)][:40]
    for q in sets:
        t=s
        for k in q: t=re.sub(re.escape(k)+r'(?=\s*;)',lambda m:k+' throw()',t,count=1)
        V.append(t)
    r,_=bat.score(a,V,fl=fl); m=min(r)
    if m<m0:
        print(a,pre,m0,'->',m,flush=True)
        open(S+('/gm/%s_%s.cpp'%(pre,a) if m==0 else '/keep/th_%s.cpp'%a),'w').write(V[r.index(m)])
print('done')
