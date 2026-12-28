# ndf.py ADDR FILE SYM FLAGS... : diff with registers hidden
import sys,os,re,difflib; S=os.environ['S']; sys.path.insert(0,S); sys.path.insert(0,'tools')
import swd,bat
a,f,sy=sys.argv[1:4]; fl=sys.argv[4:] or ['-O2']
r=swd.compf(sy,950,open(f).read(),fl)
if r=='x': print(str(swd.ERR)[-600:]); sys.exit()
A=bat.target(a); B=r[1]; print('score',bat.sc(A,B),len(A),len(B))
R=lambda v:[re.sub(r'\br([3-9]|[12]\d|3[01])\b','rN',re.sub(r'-?\d+\(r1\)','S(r1)',i)) for i in v]
for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,R(B),R(A),False).get_opcodes():
  if t!='equal': print(' @%d ours[%s]\n     want[%s]'%(j1,' ; '.join(B[i1:i2]),' ; '.join(A[j1:j2])))
