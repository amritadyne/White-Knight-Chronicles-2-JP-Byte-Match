import sys,os,struct,re,pickle; sys.path.insert(0,'tools')
from multiprocessing import Pool
from beam import *
import lift as L, vmath
R_=R
o=Original();F=load_functions();AR=L.arity_finder(o,F)
import signal,time
def job(a):
    t0=time.time()
    signal.signal(signal.SIGALRM,lambda *x:(_ for _ in ()).throw(TimeoutError()))
    signal.alarm(20)
    try: r=job_(a)
    except TimeoutError: r=(a,[('exc','slow')])
    signal.alarm(0)
    if time.time()-t0>6: print('slow %08x %d %.1f'%(a,F[a],time.time()-t0),flush=True)
    return r
def job_(a):
    n=F[a]; out=[]
    W={'functions':F,'orig':o,'arity':AR}
    try: r=L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n)),AR)
    except TimeoutError: raise
    except Exception as e: return a,[('exc',repr(e))]
    if r is None: return a,[]
    V='vec_' in r[1] or 'vector float' in r[1] or 'vsplat' in r[1]
    if not V and 'vec' not in r[1]: return a,[]
    import forms
    for k,q in forms.relifts(a,W,(r[0],r[1]+'vec_'*V,r[2])):
        if k.startswith('vec'): out.append((k[3:],(L.file_text([],q[2],[(a,q[0],q[1])]),q)))
    d={}
    for k,(x,q) in out: d.setdefault(x,(k,q))
    return a,[(k,x,q) for x,(k,q) in d.items()]
if __name__=='__main__':
    MAX=int(os.environ.get('MAX','4096'))
    if len(sys.argv)>1: A=[int(x,16) for x in sys.argv[1:]]
    else:
        M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
        A=[]
        for a,n in F.items():
            if a in M or n>MAX: continue
            W=struct.unpack('>%dI'%(n//4),o.read(a,n)[:n//4*4])
            if any(w>>26==4 and w&0x7ff!=1220 or w>>26==31 and w&0x7fe in (0x1ce,0xce) for w in W): A.append(a)
    A.sort(key=lambda a:F[a]); res={}; 
    J=int(os.environ.get('WKC2_JOBS','3'))
    with Pool(J) as p: V=p.map(job,A,chunksize=4)
    print('lifted',sum(1 for a,v in V if any(x[0]!='exc' for x in v)),'of',len(A),[ (('%08x'%a),x[1]) for a,v in V for x in v if x[0]=='exc'][:3],flush=True)
    todo=[(a,x[0],x[1]) for a,v in V for x in v if x[0]!='exc']; Q={(a,x[0]):x[2] for a,v in V for x in v if x[0]!='exc'}
    ST=os.environ['S']+'/vl.pkl'
    for i in range(0,len(todo),240):
        part={str(j):t for j,t in enumerate(todo[i:i+240])}
        r=compile_texts({j:t[2] for j,t in part.items()},{j:P.flags_at(t[0]) for j,t in part.items()})
        for j,(a,k,x) in part.items():
            v=9e8;err=''
            q=r.get(j)
            if q is None or isinstance(q,str): err=(q or 'none')[:300]; EE=err
            else:
                ob=Object(q)
                for n,sec,st,sz in ob.functions():
                    if n==f'.fn_{a:08x}':
                        s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); v=0 if s[2] else s[0]
            res[a,k]=(v,x,err)
        pickle.dump(res,open(ST+('1' if len(sys.argv)>1 else ''),'wb'))
    B={}
    for (a,k),(v,x,e) in res.items():
        if a not in B or v<B[a][0]: B[a]=(v,k,e)
    if len(A)<40:
        for a in A: print('%08x/%d'%(a,F[a]),B.get(a), [(k,v[0]) for (b,k),v in res.items() if b==a])
    from collections import Counter
    print('exact',sum(1 for v in B.values() if v[0]==0),'of',len(A),'errors',sum(1 for v in B.values() if v[0]==9e8)); print(Counter(v[1] for v in B.values() if v[0]==0))

    ex={}
    for (a,k),(v,x,e) in sorted(res.items(),key=lambda z:len(z[1][1])):
        if v==0: ex.setdefault(a,Q[a,k])
    ep=os.environ['S']+'/exact.pkl'
    old=pickle.load(open(ep,'rb')) if os.path.exists(ep) else {}
    old.update(ex); pickle.dump(old,open(ep,'wb')); print('exact.pkl',len(old))
