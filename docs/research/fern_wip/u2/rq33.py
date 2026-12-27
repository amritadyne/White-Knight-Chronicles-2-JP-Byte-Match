import os,sys,re
S=os.environ['S']
sys.path.insert(0,S+'/u2')
import tryd
z=open(S+'/u2/last_00b5888c.cpp.b').read(); a=z.index('struct Pr {'); b=z.index('struct T { int z; Q')
V=[];N=[]
B=['struct Bb : stub_C { u32 rc; Pq b; virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pq b; Bb() { tc(); } void tc() volatile {} virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pq b; Bb() : b() {} virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pq b; Bb(int) {} virtual ~Bb(); };']
D=['D() { cl(); } void cl() volatile { v = 0; }','D() { ((Bb*)this)->tc2(); v = 0; }','D() { cl(this); } static void cl(volatile D* d) { d->v = 0; }','D() { cl(this); } static void cl(void* d) { ((D*)d)->v = 0; }','D() { v = 0; tk(); } void tk() volatile {}','D() : v(0) { tk(); } void tk() volatile {}','D() { tk(); v = 0; } void tk() volatile {}','D() : v(0) { tk(this); } static void tk(const volatile void*) {}']
F=['','p->tk2(); ','p->tk2(); r->tk2(); ']
for bb in B:
 for d in D:
  for f in F:
   b2=bb.replace('virtual ~Bb','void tc2() volatile {} virtual ~Bb'); dd='struct D : Bb { u32 v; %s void tk2() volatile {} virtual ~D(); };'%d
   if 'Bb(int)' in bb: dd=dd.replace('D() {','D() : Bb(0) {').replace('D() : v(0)','D() : Bb(0), v(0)')
   V.append((z[:a]+b2+' '+dd+'\n'+z[b:]).replace('p->v = a;',f+'p->v = a;')); N.append((B.index(bb),D.index(d),F.index(f)))
r=tryd.score('00b5888c',V,['-O3']); o=sorted(range(len(V)),key=lambda i:r[i][0]); print([(r[i][0],N[i]) for i in o[:8]])
m=o[0]; print('; '.join(r[m][1])[:900])
if r[m][0]==0: open(S+'/gm/o3_00b5888c.cpp','w').write(V[m])
