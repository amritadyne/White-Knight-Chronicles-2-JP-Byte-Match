import os,sys
S=os.environ['S']
sys.path.insert(0,S+'/u2')
from rp1 import *
z=open(S+'/u2/last_00b0e06c.cpp').read(); V=[]
z='// the function starts at 12 mod 16 in the original file\n__asm__(".text\\n\\tnop\\n\\tnop\\n\\tnop\\n");\n'+z
V.append(z); V.append(z.replace('cout_, s4)','cout_, "texProj ")')); V.append(z.replace('s4[], ','').replace('extern S cout_;','static const char s4[] = "texProj "; extern S cout_;'))
V.append(V[1].replace('cout_, s1)','cout_, "TexProjLib ")'))
V.append(z.replace('Ar& a = ((T*)t)->a;','const char* w = s4; Ar& a = ((T*)t)->a;').replace('cout_, s4)','cout_, w)'))
go('00b0e06c',V)
z=open(S+'/keep/zz_00b112d0.cpp').read(); go('00b112d0',[z.replace('__asm__(".text\\n");','__asm__(".text%s\\n");'%('\\n\\tnop'*k)) for k in (0,1,2,3)])
