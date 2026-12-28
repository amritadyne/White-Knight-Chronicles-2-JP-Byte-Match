# flt.py ADDR FILE SYM : score with single passes switched off (a hint at which pass makes the difference)
import os,sys; from swd import *; import bat
from multiprocessing.pool import ThreadPool
a,f,sy=sys.argv[1:4]; s=open(f).read(); T=bat.target(a)
F='tree-ccp tree-copyrename tree-ch tree-lrs tree-salias tree-store-copy-prop tree-store-ccp tree-sink ivopts rerun-cse-after-loop cse-skip-blocks gcse-lm gcse-sm gcse-las tree-dse tree-vrp crossjumping if-conversion if-conversion2 thread-jumps schedule-insns schedule-insns2 regmove expensive-optimizations force-mem caller-saves peephole2 reorder-blocks reorder-functions optimize-sibling-calls delete-null-pointer-checks unit-at-a-time inline-functions-called-once guess-branch-probability merge-constants cprop-registers loop-optimize strength-reduce'.split()
P=[f"--param {x}" for x in ('max-gcse-memory=1000','max-gcse-passes=0','large-function-growth=10','inline-unit-growth=5','large-function-insns=100','max-inline-insns-single=60','max-inline-insns-single=1000','max-cse-path-length=1','max-pending-list-length=1','inline-call-cost=1')]
J=[['-O2','-fno-guess-branch-probability']]+[['-O2','-fno-guess-branch-probability','-fno-'+x] for x in F]+[['-O2']+p.split() for p in P]
def one(i):
  try: r=compf(sy,7000+i,s,J[i]); return (bat.sc(T,r[1]) if r!='x' and r else 9999,' '.join(J[i][1:]))
  except Exception as e: return (9998,' '.join(J[i][1:]))
for r in sorted(ThreadPool(3).map(one,range(len(J)))): print(*r,end=' | ')
