import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n840 import *
def q1(t): 
  t=t.replace("  const char* q = g.cstr();\n","").replace("    while (!bad && 0 < gi)\n","    for (const char* q = g.cstr(); !bad && 0 < gi; )\n"); return t
O2=dict(NG="*g.cstr() == 127 || *g.cstr() <= '\\0'",KS='pf.ts()')
OA='#define XS_FILLG 3\n#define XS_DTJ\n#define XS_TDW 1\n#define XS_TIDY_CALL\n'
import itertools
DS=[' '.join(x) for x in itertools.permutations(('int pt = 0;','int sg = 0;','bool sd = false;'))]
if __name__=='__main__':
  J=[(mk6(dict(O2,DEC='  '+d+' bool bad = false;\n'),P0+OA,0,q1),str(i)) for i,d in enumerate(DS)]+[(mk6(dict(O2,DEC='  bool bad = false; '+d+'\n'),P0+OA,0,q1),'b%d'%i) for i,d in enumerate(DS)]
  r=run(AF,YF,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AF,'w').write(J[r[0][2]][0])
