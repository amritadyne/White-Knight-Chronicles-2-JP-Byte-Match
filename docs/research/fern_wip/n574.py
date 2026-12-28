import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n573 import *
BASE=[(t,n) for t,n in J if n in ('Cadg','Caig','Cagg','Cafg','Cacg','Ca0g','0dgcpm')]
J=[]
def direct(t):
  i=t.index(AI+A('void init(const Li_A& l) ')); j=t.index('{',i); d=0; k=j
  while 1:
    d+={'{':1,'}':-1}.get(t[k],0); k+=1
    if d==0: break
  bod=t[j:k]; t=t[:i]+t[k:]
  return t.replace('init(l);',bod)
def once(t): # init inlined through a static helper called once per clone
  return t
CV_=[('0',lambda t:t),('p',lambda t:t.replace('g = mkc(p->mg, (char*)0, cv)','g = mkc2(p->mg)').replace(AI+A('void init('),A('static inline char* mkc2(const char* p) { return mkc(p, (char*)0, mcvv0()); } ')+AI+A('void init('))),
('q',lambda t:t.replace('g = mkc(p->mg, (char*)0, cv)','g = mkc3(p->mg)').replace('struct Li_',A('static inline char* mkc3(const char* p) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }\nstruct Li_'),1)),
('r',lambda t:t.replace('try {',A('try { const Cv_A& cv = this->cv;'),1)),
('s',lambda t:t.replace('cs = mk(',A('const Cv_A& cv = this->cv; cs = mk('),1)),
('u',lambda t:t.replace(A('static inline char* mkc(const char* p, char*, const Cv_A& c)'),A('static inline char* mkc(const char* p, char*, Cv_A c)')))]
for (t,n),(cn,f),dr in itertools.product(BASE,CV_,(0,1)):
  try: x=f(t); x=direct(x) if dr else x
  except Exception as e: continue
  J.append((x,n+cn+str(dr)))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); print([(z[1][:200],J[z[2]][1]) for z in r if z[0]>9000][:2]); open(S+'/mpc.cpp','w').write(J[r[0][2]][0])
