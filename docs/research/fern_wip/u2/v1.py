import sys; C7=sys.argv[1:]; sys.argv=['x','1']
import itertools,random; from fz import *; import fv
a='00bf1610'; F_=[f for f in os.listdir(S) if f.startswith('fam_00bf1610z_008')][0]
s0=open(S+'/'+F_).read(); i=s0.index('struct resource_ref {'); j=s0.index('};',i)+2; T=bat.target(a); V={}
names='abcdefgh'; ty=dict(zip(names,['u32','u32','u32','u16','u16','u8','u32','u32']))
def mk_(order,nest,ct=1,asg=1):  # nest: list of (start,end) groups made sub-structs with user copies
    pre='';mem=[];ms=[];k=0
    while k<8:
        g=[n for n in nest if n[0]==k]
        if g:
            sub=names[k:g[0][1]]; nm='s_%s'%sub; c=' '.join('%s = o.%s;'%(x,x) for x in sub)
            pre+='struct %s { %s %s() {} %s(const %s& o) { %s } %s& operator=(const %s& o) { %s return *this; } };\n'%(nm,' '.join('%s %s;'%(ty[x],x) for x in sub),nm,nm,nm,c,nm,nm,c) if g[0][2]=='u' else 'struct %s { %s };\n'%(nm,' '.join('%s %s;'%(ty[x],x) for x in sub))
            mem.append(nm+' m'+sub); ms.append('m'+sub); k=g[0][1]
        else: mem.append(ty[names[k]]+' '+names[k]); ms.append(names[k]); k+=1
    o=[ms[z] for z in order] if order and len(order)==len(ms) else ms
    c=' '.join('%s = o.%s;'%(x,x) for x in o)
    r=pre+'struct resource_ref { '+' '.join(x+';' for x in mem)
    if ct: r+=' resource_ref() {} resource_ref(const resource_ref& o) { %s }'%c
    if asg: r+=' resource_ref& operator=(const resource_ref& o) { %s return *this; }'%c
    return r+' };'
gs=[(x,y) for x in range(8) for y in range(x+2,9)]
for k in ('u','p'):
    for g in gs:
        for ca in ((1,1),(0,0)): V[k,g,ca]=mk_(None,[g+(k,)],*ca)
    for g,h in itertools.combinations(gs,2):
        if g[1]<=h[0]: V[k,g,h]=mk_(None,[g+(k,),h+(k,)])
        if g[1]<=h[0]: V[k,g,h,0]=mk_(None,[g+(k,),h+(k,)],0,0)
rnd=random.Random(3)
for x,y in itertools.combinations(range(8),2):
    o=list(range(8)); o[x],o[y]=o[y],o[x]; V['sw',x,y]=mk_(o,[])
for x in range(8):
    for y in range(8):
        o=list(range(8)); q=o.pop(x); o.insert(y,q); V['mv',x,y]=mk_(o,[])
def g(z):
    n,(k,v)=z; r=compf('00bd4e7c',n,s0[:i]+v+s0[j:],['-O2']); 
    if isinstance(r,str): return (9999,ERR[-1][-150:])
    d=bat.sc(T,r[1]); open(S+'/v1_%03d.cpp'%d,'w').write(s0[:i]+v+s0[j:]) if d<8 else 0
    return (d,len(r[1]),k)
with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,enumerate(V.items())))
R.sort(key=lambda r:r[0]); print(a,len(T),len(R),R[:7])
