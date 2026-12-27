import os,sys,re
S=os.environ['S']; sys.path.insert(0,S); import bat
s=open(S+'/u2/ys4.cpp').read()
s=re.sub(r'struct Bs \{(.*?) virtual ~Bs\(\); \};\n.*\n',lambda m:'struct Bs {'+m[1].replace(' char z[148];','')+' };\nstruct Zz { char z[148]; ~Zz() { fn_00ac93f0((char*)this - 4); } };\n',s)
s=s.replace('struct Da : Bs { ','struct Da : Bs { Zz m_4; ').replace('/',"/")
s=re.sub(r'// as.*\n','',s)
for m,a in (('D2','00ac15ec'),('D0','00ac1718'),('D1','00ac185c')):
  t=s+'// as ._ZN2Da%sEv %s\n'%(m,a)
  r,D=bat.score(a,[t],fl=['-O2','-fno-exceptions']); print(a,r); bat.show(a,D[0],500)
  if r[0]==0: open(S+'/gm/x2_%s.cpp'%a,'w').write(t)
