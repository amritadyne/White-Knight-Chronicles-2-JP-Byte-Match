import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n440; from n440 import *
for x,c,a,m in (('_01025f88','char','01025f88','c'),('_01029930','wchar_t','01029930','w')):
  t=ov(x,c); s='_ZN11Fb%sI%sE2v4Ei'%(x,m)
  t=t.replace('if (eqi(-1, m)) return 0;','if (eqi(-1, m)) return ne(m);').replace('static bool eqi(','static int ne(const int& m) { return m != -1 ? m : !-1; } static bool eqi(',1)
  if m=='w': t=t.replace('#define XS_FILL\n','#define XS_FILL\n#define XS_FILLT\n').replace('s.appendx','s.appendy')
  r=run(a,s,[(t,'w')],['-O2']); print(a,r[0][0],r[0][1][:900] if r[0][0]>9000 else ''); open('build/try/sg_%s.cpp'%a,'w').write(t+'// as .%s %s\n'%(s,a)); open(S+'/w57%s.cpp'%m,'w').write(t)
