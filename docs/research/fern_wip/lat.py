# lat.py LIST|- OUT.pkl : lift the listed functions now; reasons of those that don't
import sys,pickle,struct,collections,multiprocessing as mp; S='/tmp/claude-0/s/551377546439/scratchpad'; sys.path.insert(0,S); sys.path.insert(0,'tools')
import lab; from relist import one
if __name__=='__main__':
    L=[int(x,16) for x in open(sys.argv[1]).read().split()]
    with mp.Pool(3,lab.init) as p: R=p.map(one,L,chunksize=2)
    D={a:r for a,z,r in R if not isinstance(r,str)}; pickle.dump(D,open(sys.argv[2],'wb')); C=collections.defaultdict(list)
    for a,z,r in R:
        if isinstance(r,str): C[r[:60]].append((z,'%08x'%a))
    print(len(L),'lift',len(D))
    for k,v in sorted(C.items(),key=lambda t:-len(t[1]))[:14]: print(len(v),k,sorted(v)[:5])
