import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n821 import *; import itertools
def sw(t):
  i=t.index('  if (io.flags() & 0x4000) {\n'); j=t.index('  } else {\n    ',i); k=t.index('\n  }\n',j)
  a=t[i+len('  if (io.flags() & 0x4000) {\n'):j]; b=t[j+len('  } else {\n'):k+1]
  return t[:i]+'  if (!(io.flags() & 0x4000)) {\n'+b+'  } else {\n'+a+'  }\n'+t[k+5:]
W={'0':lambda t:t,'sw':sw}
VV={'0':V['0'],'ac':V['ac'],'ai':lambda t:t.replace('char ac[32];','char ac[33];'),'ep':R(('char* ep; ',''),(T,T+'  char* ep;\n')),'er':R((' int er = 0;',''),(T,T+'  int er = 0;\n'))}
L={'0':V['0'],'l2':V['l2'],'l3':V['l3'],'l3r':R(('    const Pf_A& p = uf_A(io.getloc())','    const Lo& l1 = io.getloc(); const Pf_A& p = uf_A(l1)'))}
J=[]
for w in W:
  for v in VV:
    for l in L:
      try: J.append((wb(OT,gl=G['g1'],f=lambda t:W[w](VV[v](L[l](t)))),w+','+v+','+l))
      except AssertionError as e: pass
if __name__=="__main__":
  r=run(AB,YB,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AB,'w').write(J[r[0][2]][0])
