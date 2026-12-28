# wr.py LO HI: near-misses with the body as an inline g, a result variable, or nested if-else instead of early returns
# the function itself: a call result converted with a cast keeps a copy of r3 that a callee declared
# with the right type doesn't. Env MX (highest score), MN. Climbs while it gains.
import os,sys,re,glob,bat,conv
S=conv.S; conv.MX=int(os.environ.get('MX','40'))
import wrapg
conv.variants=wrapg.forms
if __name__=='__main__':
    lo,hi=int(sys.argv[1],16),int(sys.argv[2],16); k,n=(map(int,sys.argv[3].split('/'))) if len(sys.argv)>3 else (0,1)
    fs={}
    for f in glob.glob(S+'/best/*.cpp')+glob.glob(S+'/tym/p*_*.cpp')+glob.glob(S+'/keep/*.cpp'):
        a=f[-12:-4]
        if re.fullmatch('[0-9a-f]{8}',a) and lo<=int(a,16)<hi and a not in conv.have: fs.setdefault(a,[]).append(f)
    for i,a in enumerate(sorted(fs)):
        if i%n==k:
            try: conv.run(a,sorted(fs[a],key=os.path.getmtime,reverse=True))
            except Exception as e: print(a,'err',repr(e)[:80],flush=True)
    print('done',len(fs))
