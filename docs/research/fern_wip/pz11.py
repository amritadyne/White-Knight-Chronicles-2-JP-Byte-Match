import sys
from pw1 import *
F.clear(); a='00ac85a8'
s=open(S+'/keep/f85a8.cpp').read(); i=s.index("if (c == '\\\\' || c == '/') {"); j=s.index('nx:')
H=s[:i]; Tt=s[j:].replace('(void*)p == d','d == (void*)p')
H=H.replace('int f(const u8*','static inline bool sp(const char* p) { return se(*p); }\nstatic inline bool su(const u8* p) { return se(*p); }\nint f(const u8*')
BB="if (d == (void*)p) return false; while ((void*)--p > d && *p != '/') ;"
Ls=[]
def tmp(n,ty,k):
    if ty=='c': return ('const char* %s = q + %d;'%(n,k),'q = %s;'%n,'*'+n)
    if ty=='u': return ('const u8* %s = (const u8*)(q + %d);'%(n,k),'q = (const char*)%s;'%n,'*'+n)
    if ty=='v': return ('const u8* %s = (const u8*)q + %d;'%(n,k),'q = (const char*)%s;'%n,'*'+n)
    if ty=='s': return ('const s8* %s = (const s8*)(q + %d);'%(n,k),'q = (const char*)%s;'%n,'*'+n)
    if ty=='i': return ('u32 %s = (u32)(q + %d);'%(n,k),'q = (const char*)%s;'%n,'*(const char*)'+n)
    if ty=='w': return ('const void* %s = q + %d;'%(n,k),'q = (const char*)%s;'%n,'*(const char*)'+n)
for t1 in 'cuvsiw':
 for t2 in 'cuvsiw':
  for l in ('unlikely',''):
   for sh in range(4):
    a1,b1,c1=tmp('m',t1,1); a2,b2,c2=tmp('n',t2,2)
    X2="%s if (se(%s)) { %s %s goto nx; }"%(a2,c2,b2,BB)
    if sh==0: b="if (likely(!se(*q))) { if (unlikely(*q == '.')) { %s if (%s(se(%s))) { %s goto nx; } if (%s == '.') { %s } } *p++ = '/'; }"%(a1,l,c1,b1,c1,X2)
    if sh==1: b="if (likely(!se(*q))) { if (likely(*q != '.')) *p++ = '/'; else { %s if (%s(se(%s))) %s else { if (%s == '.') { %s } *p++ = '/'; } } }"%(a1,l,c1,b1,c1,X2)
    if sh==2: b="if (likely(!se(*q))) { if (unlikely(*q == '.')) { %s if (!%s(se(%s))) { if (%s == '.') { %s } } else { %s goto nx; } } *p++ = '/'; }"%(a1,l,c1,c1,X2,b1)
    if sh==3: b="if (unlikely(se(*q))) goto nx; if (unlikely(*q == '.')) { %s if (%s(se(%s))) { %s goto nx; } if (%s == '.') { %s } } *p++ = '/';"%(a1,l,c1,b1,c1,X2)
    Ls.append(H+"if (c == '\\\\' || c == '/') { "+b+" } else { *p++ = c; } "+Tt)
Ls+=[x.replace(BB,BB.replace("while ((void*)--p > d && *p != '/') ;","while ((void*)--p > d) if (*p == '/') break;")) for x in Ls]
if __name__=="__main__": add(a,Ls); run(1100)
