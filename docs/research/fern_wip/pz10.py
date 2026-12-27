import sys
from pw1 import *
F.clear(); a='00ac85a8'
s=open(S+'/keep/f85a8.cpp').read(); i=s.index("if (c == '\\\\' || c == '/') {"); j=s.index('nx:')
H=s[:i]; Tt=s[j:].replace('(void*)p == d','d == (void*)p')
H=H.replace('int f(const u8*','static inline bool sp(const char* p) { return se(*p); }\nstatic inline bool su(const u8* p) { return se(*p); }\nint f(const u8*')
Ls=[];T=[]
R0=[("se(*q)","*q == '.'"),("sp(q)","*q == '.'"),("su((const u8*)q)","*q == '.'")]
R1=["se(q[1])","sp(q + 1)","su((const u8*)q + 1)","su((const u8*)(q + 1))","se(((const u8*)q)[1])","se(*(const char*)((u32)q + 1))"]
R2=[("q[1]","se(q[2])"),("q[1]","sp(q + 2)"),("q[1]","su((const u8*)q + 2)"),("((const u8*)q)[1]","se(((const u8*)q)[2])"),("q[1]","se(((const u8*)q)[2])"),("q[1]","se(*(const char*)((u32)q + 2))")]
I1=["q++;","q = (const char*)((u32)q + 1);"]; I2=["q += 2;","q++; q++;","q = (const char*)((u32)q + 2);"]
for r0 in R0:
 for r1 in R1:
  for r2 in R2:
   for i1 in I1:
    for i2 in I2:
     for l in ('unlikely',''):
      Ls.append(H+"if (c == '\\\\' || c == '/') { if (likely(!%s)) { if (unlikely(%s)) { if (%s(%s)) { %s goto nx; } if (%s == '.' && %s) { %s if (d == (void*)p) return false; while ((void*)--p > d && *p != '/') ; goto nx; } } *p++ = '/'; } } else { *p++ = c; } "%(r0+(l,r1,i1)+r2+(i2,))+Tt); T.append((r0,r1,r2,i1,i2,l))
print(len(Ls)); add(a,Ls); run(1100)
