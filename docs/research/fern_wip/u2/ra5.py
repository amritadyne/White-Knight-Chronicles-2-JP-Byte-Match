import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/keep/qz_00b63c9c.cpp').read(); V=[]
for a in ('extern "C" u32 fn_00b63da8','extern "C" int fn_00b63da8'):
 for f in ('int id','u32 id'):
  for p in ('const int* p','const u32* p'):
   for q in ('int','u32'):
    x=s.replace('extern "C" u32 fn_00b63da8',a).replace('int id) {',f+') {').replace('const int* p',p).replace('(const int*)','('+p[:-2]+')')
    x=x.replace('int id = fn',q+' id = fn'); V.append(x)
    for o in ('const u32& id) {','const int& id) {','register int id) {'):
      V.append(x.replace(f+') {',o))
go('00b63c9c',V)
