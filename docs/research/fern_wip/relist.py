# relist.py REGEX OUT.pkl: relift why5 entries whose reason matches; print new outcome
import sys,re,pickle,struct,collections,multiprocessing as mp; S='/tmp/claude-0/s/551377546439/scratchpad'; sys.path.insert(0,S); sys.path.insert(0,'tools')
import lab,lift
def one(a):
    W=lab.W; z=W['F'][a]; lift.WHY=collections.Counter()
    try: r=lift.lift(a,struct.unpack(f'>{z//4}I',W['o'].read(a,z)),W['ar'])
    except Exception as e: return a,z,'EXC '+repr(e)[:80]
    return a,z,r if r else next(iter(lift.WHY),'?')
if __name__=='__main__':
    L=[int(l.split()[0],16) for l in open(S+'/why5.txt') if re.search(sys.argv[1],l)]
    with mp.Pool(3,lab.init) as p: R=p.map(one,L,chunksize=4)
    D={a:r for a,z,r in R if not isinstance(r,str)}; pickle.dump(D,open(sys.argv[2],'wb'))
    print(len(L),'lift now',len(D)); print(collections.Counter(r for a,z,r in R if isinstance(r,str)).most_common(12))
    open(sys.argv[2].replace('.pkl','.lst'),'w').write('\n'.join('%08x'%a for a in sorted(D,key=lambda a:lab_F[a])) if (lab_F:=__import__('common').load_functions()) else '')
