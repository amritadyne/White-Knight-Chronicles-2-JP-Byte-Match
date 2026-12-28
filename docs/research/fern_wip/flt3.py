# flt.py ADDR FILE SYM : score with single passes switched off (a hint at which pass makes the difference)
import os,sys; from swd import *; import bat
from multiprocessing.pool import ThreadPool
a,f,sy=sys.argv[1:4]; s=open(f).read(); T=bat.target(a)
F='gcse tree-pre tree-fre cse-follow-jumps tree-dominator-opts branch-count-reg defer-pop tree-loop-optimize loop-optimize2 tree-ter tree-dce tree-copy-prop forward-propagate web split-ivs-in-unroller exceptions rtti threadsafe-statics enforce-eh-specs strict-aliasing builtin tree-loop-im move-loop-invariants'.split()
P=[f"--param {x}" for x in ('max-gcse-memory=1000','max-gcse-passes=0','large-function-growth=10','inline-unit-growth=5','large-function-insns=100','max-inline-insns-single=60','max-inline-insns-single=1000','max-cse-path-length=1','max-pending-list-length=1','inline-call-cost=1')]
J=[['-O2']]+[['-O2','-fno-'+x] for x in F]+[['-O2']+p.split() for p in P]
def one(i):
  try: r=compf(sy,7000+i,s,J[i]); return (bat.sc(T,r[1]) if r!='x' and r else 9999,' '.join(J[i][1:]))
  except Exception as e: return (9998,' '.join(J[i][1:]))
for r in sorted(ThreadPool(3).map(one,range(len(J)))): print(*r,end=' | ')
