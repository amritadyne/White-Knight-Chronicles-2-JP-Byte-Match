import sys,random; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
nb=open(S+'/w24b.cpp').read(); wb=open(S+'/w27.cpp').read(); JN=[];JW=[]
def v(n,*ab):
  for b,x,J in ((nb,'_00bafa54',JN),(wb,'_00bb41b4',JW)):
    t=b
    for u,w in ab:
      u=u.replace('@',x); w=w.replace('@',x)
      if u not in t: print('no',n,u); return
      t=t.replace(u,w)
    J.append((t,(n,)))
C='{ ini(f, 0); }'
for m in ('fi','cvt','cl','wr','st.w','sa','this->loc','this->gc','this->igf','this->pf','this->ign','this->gf','this->ipc'): 
  v('A'+m,(C,'{ %s = 0; ini(f, 0); }'%m)); 
  if m not in('this->loc',): v('B'+m,(C,'{ ini(f, 0); %s = %s; }'%(m,{'fi':'f','cl':'false','wr':'false','cvt':'0'}.get(m,m))))
v('init2',(C,'{ Sb@<E>::init(); ini(f, 0); }'))
v('fctor',(C,': cvt(0), wr(false), cl(false), fi(0) { ini(f, 0); }'))
v('two',(C,'{ ini(0, 0); ini(f, 0); }'))
v('two1',(C,'{ ini(f, 0); ini(f, 0); }'))
v('two2',(C,'{ ini(f, 0); ini(f, 2); }'))
v('enumw',('void ini(Fi@* f, int w)','enum Wf { nw, op, cf }; void ini(Fi@* f, Wf w)'),('ini(f, 0)','ini(f, nw)'),('ini(0, 2)','ini(0, cf)'),('w == 1','w == op'))
v('mbdef',('static Mb@ sti;','static const Mb@ sti = {0,0,0};'))
v('cvtf',('st = sti; cvt = 0;','st = sti; initcvt(0);'),('void ini(','void initcvt(void* c) { cvt = c; } void ini('))
for a,b,J,sy in (('nar',nb,JN,('00baf4d4','_ZN10W_00bafa54C2Ev')),('wide',wb,JW,('00bb46bc','_ZN10W_00bb41b4C2Ev'))):
  R=run(*sy,J,['-O2']); print(a,[(x[0],J[x[2]][1][0],x[1][:300] if x[0]>9000 else '') for x in R])
