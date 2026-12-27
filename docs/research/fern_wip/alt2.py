# alt2.py: R('ADDR',[(old,[new,...]),...]) applies every combination of replacements to the best kept source, scores, keeps the best; zero -> verified by try and stored in hkok
import os,itertools,subprocess,re,sys; S=os.environ['S']; os.environ.setdefault('FL','-O3 -fno-strict-aliasing -fno-exceptions')
import bat
def ex(s): return s.split("'''")[0]
def R(a,rs,sym=None,show=900):
    p=S+'/keep/hj_%s.cpp'%a; s=open(p).read(); V=[]
    for o,_ in rs:
        if o not in s: print(a,'NOT FOUND:',o[:80]); return
    for c in itertools.product(*[[o]+n for o,n in rs]):
        t=s
        for (o,_),n in zip(rs,c): t=t.replace(o,n)
        V.append(t)
    W=[re.sub(r'// as \S+','// as '+sym,t) if sym and i else t for i,t in enumerate(V)]
    r=[]; D={}
    if sym:
        r0,d0=bat.score(a,W[:1]); r1,d1=bat.score(a,W[1:]); r=r0+r1; D={0:d0.get(0)}; D.update({k+1:v for k,v in d1.items()})
    else: r,D=bat.score(a,W)
    k=min(range(len(W)),key=lambda i:r[i]); print(a,r[:int(os.environ.get("NR","14"))],'best',k,r[k],flush=True)
    if r[k]==0:
        f='build/try/kp_%s.cpp'%a; open(f,'w').write('// flags: %s\n'%os.environ['FL']+bat.PRE+W[k])
        o=subprocess.run([sys.executable,'tools/try.py',f]+os.environ['FL'].split(),capture_output=True,text=True).stdout; print(o.strip()[-160:])
        if '100' in o or 'MATCH' in o: open(S+'/hkok/%s.cpp'%a,'w').write(open(f).read()); print('KEPT',a)
        os.remove(f)
    elif r[k]<r[0]:
        open(p,'w').write(W[k]); bat.show(a,D[k],show) if D.get(k) else None
