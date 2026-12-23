# whyall.py OUT: every unlifted function below 0xbd0000: first real reason, size
import sys,struct,collections,multiprocessing as mp; S='/tmp/claude-0/s/551377546439/scratchpad'; sys.path.insert(0,S); sys.path.insert(0,'tools')
import lab,lift
def init(): lab.init()
def one(a):
    W=lab.W; z=W['F'][a]; w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); lift.WHY=collections.Counter()
    try: r=lift.lift(a,w,W['ar'])
    except Exception as e: return a,z,'EXC '+repr(e)[:60]
    return a,z,'' if r else next(iter(lift.WHY),'?')
if __name__=='__main__':
    import pickle,glob,re; from common import load_functions; F=load_functions(); D=set(); [D.update(pickle.load(open(i,'rb'))) for i in glob.glob(S+'/lat*.pkl')]; m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}; L=[a for a in F if a<0xbd0000 and a not in m and a not in D]; print(len(L))
    with mp.Pool(3,init) as p: R=p.map(one,L,chunksize=8)
    with open(sys.argv[1],'w') as f:
        for a,z,k in R: f.write(f'{a:08x} {z} {k or "LIFT"}\n')
    n=collections.Counter(); b=collections.Counter(); sm=collections.Counter()
    for a,z,k in R: n[k]+=1; b[k]+=z; sm[k]+=z<=256
    for k,v in b.most_common(34): print(f'{v//1024:6d} KB {n[k]:5d} {sm[k]:4d}<=256  {k or "LIFT"}')
