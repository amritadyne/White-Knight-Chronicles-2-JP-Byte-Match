import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n568 import *
sy='_ZN11Mp_01033f74C1Ejb'; J=[]
FB1=FB.split('struct B0_')[0]; AI='__attribute__((always_inline)) '
flds=re.search(A(r'struct Mp_A \{ void\* v; u32 r; (.*?;) *\n'),b).group(1)
rest=b[:i][b[:i].index(m.group(0)):]; rest=rest[rest.index('\n')+1:]; print(repr(flds),repr(rest[:300]))
def mk1(mode,ai,ini):
  t=b[:i][:b[:i].index(m.group(0))]
  tid=rest[:rest.index('void init(')]
  t+=FB1
  I=(AI if ai&1 else '')+A('void init(const Li_A& l) ')+body
  c=' in(i) { ' if ini==0 else ' { in = i; '
  if mode==0: # base holds all
    t+=A('struct Mb0_A : Fb_A { ')+flds+'\n'+tid+I+A('\n Mb0_A(u32 r, bool i) : Fb_A(r)'+(', in(i) {}' if ini==0 else ' { in = i; }')+' virtual ~Mb0_A() { tidy(); } };\n')
    t+=A('struct Mp_A : Mb0_A { Mp_A(u32 r, bool i); virtual ~Mp_A(); };\nMp_A::Mp_A(u32 r, bool i) : Mb0_A(r, i) { Li_A l("C"); init(l); }\n')
  elif mode==1: # empty middle
    t+=A('struct Mb0_A : Fb_A { Mb0_A(u32 r) : Fb_A(r) {} virtual ~Mb0_A() {} };\nstruct Mp_A : Mb0_A { ')+flds+'\n'+tid+I+A(' Mp_A(u32 r, bool i); virtual ~Mp_A(); };\nMp_A::Mp_A(u32 r, bool i) : Mb0_A(r)'+(', in(i) {' if ini==0 else ' { in = i;')+' Li_A l("C"); init(l); }\n')
  elif mode==2:
    t+=A('struct Mb0_A : Fb_A { ')+flds+'\n'+tid+I+A('\n Mb0_A(u32 r, bool i) : Fb_A(r)'+(', in(i) {' if ini==0 else ' { in = i; ')+' Li_A l("C"); init(l); } virtual ~Mb0_A() { tidy(); } };\n')
    t+=A('struct Mp_A : Mb0_A { Mp_A(u32 r, bool i); virtual ~Mp_A(); };\nMp_A::Mp_A(u32 r, bool i) : Mb0_A(r, i) { }\n')
  if ai&2:
    for f in ('mkc(','mk(','mcw('): t=re.sub(r'static inline (\S+ )'+re.escape(f),lambda q:'static inline '+AI+q.group(1)+f,t,count=1)
    t=t.replace('static inline void gv(','static inline '+AI+'void gv(')
  return t+'// as .%s %s\n'%(sy,a)
for mode,ai,ini in itertools.product((0,1,2),(1,3),(0,1)): J.append((mk1(mode,ai,ini),'%d%d%d'%(mode,ai,ini)))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/mpc.cpp','w').write(J[r[0][2]][0])
