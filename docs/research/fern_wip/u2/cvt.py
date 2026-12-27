import os,sys; S=os.environ['S']; sys.path.insert(0,S)
import conv,bat
s=open(S+'/gm/o3_00b2f3c0.cpp').read()
import re
s=s.replace('volatile Sb* s','Sb* s').replace('((Sb*)s)','s').replace('(Sb*)s','s')
V=conv.variants(s); print(len(V)); r,_=bat.score('00b2f3c0',[s]+V,fl=['-O3']); print(r)
for a in ('00b41b28','00b48040','00b332a4'):
  import glob
  f=[x for x in glob.glob(S+'/best/%s.cpp'%a)+glob.glob(S+'/keep/*%s.cpp'%a)]; t=open(f[0]).read(); V=conv.variants(t); r,_=bat.score(a,[t]+V,fl=['-O2']); print(a,f[0][-20:],len(V),r[:40])
