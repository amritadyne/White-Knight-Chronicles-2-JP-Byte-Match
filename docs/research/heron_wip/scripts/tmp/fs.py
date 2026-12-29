import sys,re,itertools; sys.path.insert(0,'build/heron')
from nsc import *
F='tree-ch tree-loop-optimize ivopts tree-vrp loop-optimize tree-ccp tree-dominator-opts tree-pre tree-sink tree-ter tree-copyrename tree-fre tree-dse tree-dce tree-copy-prop gcse cse-follow-jumps cse-skip-blocks rerun-cse-after-loop if-conversion if-conversion2 crossjumping reorder-blocks schedule-insns schedule-insns2 regmove expensive-optimizations peephole2 strict-aliasing thread-jumps branch-count-reg move-loop-invariants optimize-sibling-calls caller-saves force-mem delete-null-pointer-checks rename-registers tree-salias tree-store-ccp tree-store-copy-prop web tree-lrs merge-constants split-ivs-in-unroller tree-loop-im tree-loop-ivcanon cprop-registers defer-pop guess-branch-probability ipa-pure-const unit-at-a-time'.split()
for ad in sys.argv[1:]:
  s=open('build/heron/uk/%s.cpp'%ad).read(); fl=re.search(r'(?m)^// flags: (.*)$',s).group(1); b0=ns(s)
  def sc(f):
    try: return ns(s.replace('// flags: '+fl,'// flags: '+f,1))
    except Exception: return 10**9
  R=sorted((sc(fl+' -fno-'+f),f) for f in F)
  print(ad,b0,[x for x in R if x[0]<b0][:6],flush=True)
  g=[f for v,f in R if v<b0][:5]
  if g:
    R2=sorted((sc(fl+''.join(' -fno-'+x for x in c)),c) for c in itertools.combinations(g,2)) or [(R[0][0],(g[0],))]
    b=min(R2[0],(R[0][0],(R[0][1],)))
    open('build/heron/uk/%s.cpp'%ad,'w').write(s.replace('// flags: '+fl,'// flags: '+fl+''.join(' -fno-'+x for x in b[1]),1)); print('  ',b)
