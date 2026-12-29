import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/000df660.cpp').read()
d='void fn_00074fc0(int, int);'; assert d in s
R=[]
for r in ('void','int'):
  for a in ('int','u32','s64','short','u16','const int&'):
    for b in ('int','u32','s64','bool','u8','short','u16','float'):
      R.append((ns(s.replace(d,'%s fn_00074fc0(%s, %s);'%(r,a,b))),r,a,b))
R.sort(); print(R[:6])
print(ns(s.replace(d,'void fn_00074fc0(int, ...);')), ns(s.replace(d,'void fn_00074fc0(...);')))
