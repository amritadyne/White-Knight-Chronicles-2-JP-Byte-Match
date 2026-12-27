# greedy.py OUTDIR FILE...: all mechanical rewrites (arrays, struct reads, float zeros, bool flags, tables, bit clears, sums), best first until none helps
import sys,re,os,subprocess; sys.path.insert(0,'tools/research/menu'); import cut,sel,alc,inl,phi,shp,sml,tailm,typ,chain,lvec,vary,arr,fld,zf,pad,pw,clr,adall,absx
from concurrent.futures import ThreadPoolExecutor
def forms(s,a,d=None,z=1):
    R=[]
    for f in (lambda:arr.forms(s),lambda:lvec.forms(s),lambda:chain.forms(s),lambda:typ.forms(s),lambda:tailm.forms(s),lambda:sml.forms(s,z),lambda:shp.forms(s,d),lambda:alc.forms(s),lambda:inl.forms(s),lambda:sel.forms(s),lambda:phi.forms(s,z,d),lambda:fld.forms(s),lambda:zf.forms(s,a),lambda:pw.forms(s),lambda:clr.forms(s),lambda:[x for x in pad.forms(s) if not x[0].endswith('+b')],lambda:[] if 'ad(u32 i' in s else adall.forms(s,a),lambda:[('exit1',absx.oneexit(absx.absx(s)))]):
        try: R+=f()
        except Exception: pass
    if d is not None:
        try: R+=cut.forms(s,d)
        except Exception: pass
    return [(n,t) for n,t in R if t!=s]
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=z=vary.score(s)[0]; b=s; k=[]; bad=set(); seen={hash(s)}
    if z>=9: return a,z0,z,''
    for r in range(8):
        import fast; df=fast.run(b,True)
        C=[(n,t) for n,t in forms(b,a,df,z) if n not in bad]
        P=[]
        for n,t in C:
            hh=hash(t)
            if hh in seen: continue
            seen.add(hh); P.append((vary.score(t)[0],n,t))
            if P[-1][0]<=z*.6: break
        P.sort(key=lambda q:q[0])
        if not P or P[0][0]>=z: break
        for q,n,t in P:
            if q>z+.02: bad.add(n)       # clearly wrong for this function: not tried again
        z,n,b=P[0]; k.append(n)
        if z==0: break
    o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'
    if z<z0: os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(b)
    return a,z0,z,'+'.join(k)
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80])
    print(*r,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
