# cont.py I N OUT.pkl MAXSCORE ROUNDS SECONDS NEAR...: greedy continuation from saved near states, every FAST form each round, beam of 3
import sys,re,pickle,time; sys.path.insert(0,'tools')
from beam import *; import beam
T0=time.time(); I,N=int(sys.argv[1]),int(sys.argv[2]); OUT=sys.argv[3]; MX,RD,SEC=map(int,sys.argv[4:7])
P._worker_init(); beam._W.update(P._W)
m={int(l[:8],16) for l in open('/home/user/land/build/check_base4.log') if re.search(r'\bMATCH\b',l)}
C={}
for f in sys.argv[7:]:
    for a,x in pickle.load(open(f,'rb')).items():
        if a not in m and x[0]<MX and (a not in C or x[0]<C[a][0]): C[a]=x
L=sorted(C,key=lambda a:C[a][0])[I::N]; win={}; near={}
st={a:([(C[a][0],C[a][1])],{C[a][1][2] if len(C[a][1])>3 else C[a][1][1]}) for a in L}
for rd in range(RD):
    for i in range(0,len(L),12):
        if time.time()-T0>SEC: break
        G=[a for a in L[i:i+12] if a not in win]; T={}; K={}
        for a in G:
            sts,seen=st[a]
            for s,v in sts:
                d,c,k=v[-3:]
                try: mv=beam._moves((a,d,c,k,False))
                except Exception: mv=[]
                for q in (mv[1] if isinstance(mv,tuple) else mv):
                    n,d2,c2=q[0],q[-3] if len(q)>3 else q[1],q[-2] if len(q)>3 else q[2]; k2=q[-1] if len(q)>3 else k
                    if c2 in seen: continue
                    seen.add(c2); t=f'{a} {len(T)}'; T[t]=file_text([],k2,[(a,d2,c2)]); K[t]=(v[0]+' '+n if len(v)>3 else n,d2,c2,k2)
        if not T: continue
        r=compile_texts(T,{t:P.flags_at(int(t.split()[0])) for t in T})
        for t,x in r.items():
            if isinstance(x,str): continue
            a=int(t.split()[0]); s=beam._score((t,x,a))[1][0]; st[a][0].append((s,K[t]))
        for a in G:
            st[a][0].sort(key=lambda x:x[0]); del st[a][0][3:]
            s,v=st[a][0][0]
            if s==0: win[a]=v[-3:]; print('%08x 0 %s'%(a,v[0]),flush=True)
            elif s<C[a][0]: near[a]=(s,v)
    pickle.dump(win,open(OUT,'wb')); pickle.dump(near,open(OUT[:-4]+'.near','wb')); print('round',rd,len(L),'match',len(win),'better',len(near),int(time.time()-T0),flush=True)
