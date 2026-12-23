"""port.py [ADDR...]: port each solved file in dtok to the unmatched functions of the same opcode shape"""
import os,sys,re,struct,itertools,glob,subprocess
S=os.environ['S']; args=sys.argv[1:]; sys.path.insert(0,'tools'); sys.path.insert(0,'tools/research'); sys.argv=['x']
from shape_scan import fs
from common import Original
o=Original()
def solved():
    r=set(open(S+'/m_now.txt').read().split())
    for p in glob.glob(S+'/dtok/*.cpp'): r|=set(re.findall(r'// as \S+ ([0-9a-f]{8})',open(p).read()))
    return r
now=solved()
def key(a):
    n=fs[a]; b=o.read(a,n); k=[]
    for i in range(0,n,4):
        w=struct.unpack('>I',b[i:i+4])[0]; op=w>>26
        if op==31: k.append(w)
        elif op==18: k.append((18,w&3))
        elif op in (14,15,32,33,34,35,36,37,38,39,40,41,44,45,48,50,52,54,58,62,10,11): k.append(w>>16)
        else: k.append(w)
    return tuple(k)
def parts(a):
    n=fs[a]; b=o.read(a,n); c=[]; d=[]
    for i in range(0,n,4):
        w=struct.unpack('>I',b[i:i+4])[0]; op=w>>26
        if op==18 and w&1:
            q=w&0x3fffffc; q-=0x4000000 if q&0x2000000 else 0
            c.append((a+i+q,struct.unpack('>I',b[i+4:i+8])[0] in (0x60000000,0xe8410028) if i+4<n else True))
        elif op in (14,32,33,34,35,36,37,38,39,40,41,44,45,48,50,52,54,58,62) and (w>>16)&31!=2:
            v=w&0xffff; d.append(v-0x10000 if v&0x8000 else v)
    return c,d
un={}
for a in fs:
    if '%08x'%a not in now and fs[a]<=2500: un.setdefault((fs[a]),[]).append(a)
def mt(p):
    r=subprocess.run(['python3','tools/try.py',p],capture_output=True,text=True).stdout
    return re.findall(r'([0-9a-f]{8}) +100\.00% MATCH',r)
tot=0
for p in sorted(glob.glob(S+'/dtok/*.cpp')):
    base=os.path.basename(p)[:8]
    if args and base not in args: continue
    s=open(p).read(); tags=re.findall(r'// as (\S+) ([0-9a-f]{8})',s)
    body=s[:s.index('// as')]
    for sym,x in tags:
        X=int(x,16); kx=key(X); cx,dx=parts(X)
        for q in un.get(fs[X],[]):
            if '%08x'%q in now or key(q)!=kx: continue
            cq,dq=parts(q); m={}; ok=True
            t=body
            for (u,_),(v,_) in zip(cx,cq): m['%08x'%u]='%08x'%v
            m[x]='%08x'%q
            t=re.sub(r'(?<![0-9a-f])([0-9a-f]{8})(?![0-9a-f])',lambda k:m.get(k[1],k[1]),t)
            for (_,n1),(v,n2) in zip(cx,cq):
                if n1!=n2: ok=False
            dl=sorted({b-a for a,b in zip(dx,dq)}-{0})
            pads=list(re.finditer(r'char (\w+)\[(\d+)\]',t)); cand=[[0]+dl+[-z for z in dl if -z not in dl] for _ in pads]
            sym2=re.sub(r'[0-9a-f]{8}',lambda k:m.get(k[0],k[0]),sym)
            f=f'build/try/dt/port_{q:08x}.cpp'; hit=False
            im=dict((a,b) for a,b in zip(dx,dq) if a!=b)
            for c in itertools.islice(itertools.product(*cand),60 if dl else 1):
                if dl and not any(c): 
                    if pads: continue
                u=''; e=0; bad=False
                for z,k in zip(c,pads):
                    N=int(k[2])+z; bad|=N<1; u+=t[e:k.start()]+f'char {k[1]}[{N}]'; e=k.end()
                if bad: continue
                u+=t[e:]
                open(f,'w').write(u+f'// as {sym2} {q:08x}\n')
                if '%08x'%q in mt(f): hit=True; break
            print(base,'->','%08x'%q,'MATCH' if hit else 'no '+str(dl)[:40],'' if ok else 'nop differs')
            if hit: os.replace(f,f'{S}/dtok/{q:08x}.cpp'); now.add('%08x'%q); tot+=1
print('ported',tot)
