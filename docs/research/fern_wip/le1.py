import ld5; from ld5 import *
F.clear(); import random
VV=[('f0','0'),('f2','0'),('f4','4096'),('f6','4096')]
# 00b82d90
D9='struct Ms { u16 f0, f2, f4, f6; int f8; float fc, f10; int f14x; u32 f18; float f1c, f20, f24; int f28; float f2c; u16 f30, f32, f34, f36; int f38; u32 f3c; int f40, f44, f48, f4c; Ms(); };\n'
D9=D9.replace('int f14x;','float f14;')
A=dict(f0='0',f2='0',f4='4096',f6='4096',f8='0',fc='1.0f',f10='2048.0f',f14='2048.0f',f18='0',f1c='1.0f',f20='2048.0f',f24='2048.0f',f28='0',f2c='1.0f',f30='0',f32='0',f34='4096',f36='4096',f38='0',f3c='0xffffff00',f40='0',f44='0',f48='0',f4c='0')
ks=list(A)
def body(o): return ' '.join('%s = %s;'%(k,A[k]) for k in o)
def nm(a,k,h,o,cls): A_(a,k,W0+h+'%s::%s() { %s }\n// as ._ZN%d%sC1Ev %s\n'%(cls,cls,body(o),len(cls),cls,a))
nm('00b82d90','decl',D9,ks,'Ms'); nm('00b82d90','rev',D9,ks[::-1],'Ms')
R=random.Random(1)
SB='struct Sx { u16 a, b, c, d; int e; float f, g, h; Sx() { a = 0; b = 0; c = 4096; d = 4096; e = 0; f = 1.0f; g = 2048.0f; h = 2048.0f; } };\n'
if __name__=='__main__': main()
