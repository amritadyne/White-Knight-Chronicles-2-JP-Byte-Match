import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n481; from n481 import *
b=open(S+'/w80.cpp').read()
o='struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };'; assert o in b
N={'b':o,'z3':'struct Nd { u32 w; union { u32 cnt; u16 s[2]; u8 z[3]; };','z3a':'struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; u8 z[3]; };',
'uz':'union Nd { struct { u32 w; union { u32 cnt; u16 s[2]; }; }; u8 z[3]; ','uz8':'union Nd { struct { u32 w; union { u32 cnt; u16 s[2]; }; }; u8 z[8]; u8 y[3]; ',
'uu':'union Nd { struct { u32 w; u32 cnt; }; struct { u32 w1; u16 s[2]; }; struct { u8 z[3]; u8 y; u32 r; }; ',
'uv':'struct Nd { union { struct { u32 w; u32 cnt; }; struct { u32 w1; u16 s[2]; }; struct { u8 z[3]; u8 y; u32 r; }; }; ',
'w3':'struct Nd { union { u32 w; u8 z[3]; }; union { u32 cnt; u16 s[2]; };',
's5':'struct Nd { union { u32 w; u8 z[5]; }; union { u32 cnt; u16 s[2]; };'}
J=[(b.replace(o,v),k) for k,v in N.items()]
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:30]); open(S+'/w81.cpp','w').write(J[r[0][2]][0])
