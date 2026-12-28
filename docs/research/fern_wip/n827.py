import os,sys,re,itertools,collections; S=os.environ['S']; sys.path.insert(0,S); from n826 import *
def body(outer,inner,sform,gform,lform):
  D={'a':'char ac[32];','p':'char* ep;','e':'int er = 0;'}
  def f(t):
    t=t.replace('    char ac[32]; char* ep; int er = 0;\n','    '+' '.join(D[c] for c in inner)+'\n')
    t=t.replace(T,T+''.join('  %s\n'%D[c] for c in outer))
    return t
  return f
T='  int an = -1;\n'
J=[]
for r in range(4):
  for o in itertools.permutations('ape',r):
    rest=[c for c in 'ape' if c not in o]
    for i in itertools.permutations(rest):
      J.append((wb(OT,gl=G['g1'],f=body(o,i,0,0,0)),''.join(o)+'/'+''.join(i)))
if __name__=='__main__':
  d=collections.defaultdict(list)
  with Pool(3) as p:
    for a,b in p.map(one,J): d[b].append(a)
  print(sig(bat.target(AB)))
  for k in d: print(k,d[k])
