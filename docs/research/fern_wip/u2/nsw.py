# nsw.py K/N [MAX]: number of declarations before each near miss of best.txt
import os,sys,bat,time,glob
S=os.environ['S']; k,n=map(int,sys.argv[1].split('/')); mx=int(sys.argv[2]) if len(sys.argv)>2 else 60
now=set(open(S+'/m_now.txt').read().split()); L=[]
for l in open(S+'/best.txt'):
    p=l.split()
    if p[0] in now or not 0<int(p[1])<=mx: continue
    L.append((int(p[1]),p[0],p[2],p[3:]))
L.sort(key=lambda x:(len(bat.target(x[1]))>400,x[0]))
Q=[0,1,2,3,4,5,6,7,9,11,13,16,19,23,27,31,37,43,51,61]
def src(f):
    for d in ('gm','keep','hkok','.'):
        for q in (f'{S}/{d}/{f}',):
            if os.path.exists(q): return open(q).read()
for i,(s,a,f,fl) in enumerate(L):
    if i%n!=k: continue
    z=src(f)
    if z is None: print(a,'nofile',f,flush=True); continue
    if os.path.exists('/home/user/x'): pass
    try: r,D=bat.score(a,[''.join('extern int zz%d;'%j for j in range(q))+'\n'+z for q in Q],n=1,w=1,fl=fl)
    except Exception as e: print(a,'err',e); continue
    b=min(r); w='*' if b<min(s,r[0]) else ' '
    print(w,a,s,r[0],b,Q[r.index(b)],f,flush=True)
