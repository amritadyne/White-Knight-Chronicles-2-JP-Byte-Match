import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n800; from n800 import *; from n801 import IB
def inv(t):
  a='''  else if ('0' <= *f && *f <= '9') {
    if (o == 1 || o == 3) '''
  i=t.index(a); j=t.index("  } else if (o == 2) *st |= 2;\n",i); k=t.index("  else { f = ",j); e=t.index('\n',k)+1
  blk=t[i+len("  else if ('0' <= *f && *f <= '9') {\n"):j]; mo=t[k+7:e-1]
  t=t[:i]+"  else if (!('0' <= *f && *f <= '9')) {\n    if (o == 2) *st |= 2;\n    else "+mo+"\n  } else {\n"+blk+"  }\n"+t[e:]
  a="  else if ('0' <= *f && *f <= '9') {\n    if (o == 4) "
  i=t.index(a); j=t.index("  } else if (o == 4) f = ",i); e=t.index("  else *st |= 2;\n",j); l=t[t.index('f = ',j):e].strip()
  blk=t[i+len("  else if ('0' <= *f && *f <= '9') {\n"):j]
  return t[:i]+"  else if (!('0' <= *f && *f <= '9')) {\n    if (o == 4) "+l+"\n    else *st |= 2;\n  } else {\n"+blk+"  }\n"+t[e+len("  else *st |= 2;\n"):]
def ref(t):
  t=t.replace('int* st','int& st').replace('*st','st'); return t
def tm(t):
  t=t.replace('int* t)','Tm_A* t)').replace('union Uo_A','struct Tm_A { int s, m, h, md, mo, y; };\nunion Uo_A').replace('t[4]','t->mo').replace('t[3]','t->md')
  return t
def ios(t): return t.replace('void* io','Io_A& io').replace('union Uo_A','struct Io_A { int x; };\nunion Uo_A')
def comp4(*fs):
  def f(t):
    for g in fs: t=g(t)
    return t
  return f
SR='_ZNK11Tg_0104cc0411do_get_dateE11Ii_0104cc04S0_%sPS1_'
if __name__=='__main__':
  import itertools
  J=[]
  for w in (0,1):
   for s in (0,1,2):
    for c in itertools.product((0,1),repeat=4):
      fs=[g for g,x in zip((inv,ref,tm,ios),c) if x]
      SN2='_ZNK11Tg_0104cc0411do_get_dateE11Ii_0104cc04S0_'+('R11Io_0104cc04' if c[3] else 'Pv')+('Ri' if c[1] else 'Pi')+('P11Tm_0104cc04' if c[2] else ('Pi' if c[1] else ('S3_' if c[3] else 'S2_')))
      J.append((mk5(w,0,s,itc=IB,f=comp4(*fs),SN='SYM').replace('SYM',SN2),SN2,'%d%d%s'%(w,s,''.join(map(str,c)))))
  best=[]
  import collections; G=collections.defaultdict(list)
  for t,y,n in J: G[y].append((t,n))
  for y,L in G.items():
    r=shape(AN,y,L,['-O2']); best+=[(x[0],x[1],L[x[2]][0]) for x in r]
  best.sort(key=lambda x:x[:2]); print([x[:2] for x in best][:14],best[-1][:2]); open(S+'/ng_0104cc04.cpp','w').write(best[0][2])
