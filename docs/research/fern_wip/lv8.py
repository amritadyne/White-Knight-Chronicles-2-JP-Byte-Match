from lv import *
import random,time,difflib
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1); t0=time.time()
a=int(sys.argv[1],16); ev=events(a); LIM=float(sys.argv[3]) if len(sys.argv)>3 else 95
idx=[i for i,e in enumerate(ev) if e[0]=='info' and 12 not in e[2] or e[0]=='info' and e[2].get(12) and e[2][12][0]!='vt' and e[2][0][0]!='g']
def norm(b):
    w=struct.unpack('>%dI'%(len(b)//4),b); return [x&0xffff0000 if (x>>16&31)==2 and x>>26 in(32,48) else (x>>26)<<26 if x>>26 in(16,18) else x for x in w]
tg=norm(o.read(a,fs[a]))
def dist(q):
    s=difflib.SequenceMatcher(None,tg,q,False); return len(tg)+len(q)-2*sum(m.size for m in s.get_matching_blocks())
def mk(p,l,fl):
    e2=list(ev)
    for i,j in zip(idx,p): e2[i]=ev[j]
    return H.source(o,e2,l,dict(flag=fl))
def run(P):
    T={('%08x'%a,)+k:mk(*k) for k in P}; r=compile_texts(T,H.FLAGS.split()); out=[]
    for k,x in r.items():
        if isinstance(x,str): print(x[:300]); continue
        ob=Object(x)
        for name,sec,s,size in ob.functions():
            if name==H.SYMBOL:
                f,ex=compare(ob.section_bytes(sec)[s:s+size],o.read(a,fs[a]),reloc_masks(ob,sec,s,size)); out.append((0 if ex else 1+dist(norm(ob.section_bytes(sec)[s:s+size])),k[1:]))
    return sorted(out,key=lambda z:z[0])
bss=sorted((i for i in idx if ev[i][1]>=0x1550000),key=lambda i:ev[i][1]); dat=sorted((i for i in idx if i not in bss),key=lambda i:ev[i][1])
def merge():
    x,y=list(bss),list(dat); p=[]
    while x or y: p.append((x if y==[] or x and random.random()<len(x)/(len(x)+len(y)) else y).pop(0))
    return tuple(p)
P={(tuple(idx),l,fl) for l in range(3) for fl in ('',H.FLAG0)}|{(merge(),0,H.FLAG0) for _ in range(60)}
R=run(P); best=R[0]; print(len(idx),best[0]); seen=set(P); beam=R[:6]
while best[0] and time.time()-t0<LIM:
    N=set()
    while len(N)<60:
        q=random.choice(beam)[1]; p=list(q[0])
        for _ in range(random.choice((1,1,2,3))):
            i=random.randrange(len(p)); x=p.pop(i); p.insert(min(len(p),max(0,i+random.choice((-3,-2,-1,1,2,3,random.randint(-9,9))))),x)
        N.add((tuple(p),q[1],q[2]))
    N-=seen; seen|=N
    R=run(N); beam=sorted(beam+R,key=lambda z:z[0])[:6]
    if beam[0][0]<best[0]: best=beam[0]; print(round(time.time()-t0),best[0])
print('%08x'%a,best, [hex(ev[i][1]) for i in best[1][0]])
