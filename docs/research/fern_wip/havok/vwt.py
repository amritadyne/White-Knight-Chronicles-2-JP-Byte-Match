"""vwt.py: sites(b): member reads through a differently typed view (vw(p)->m): changes copies, reloads and operand order."""
import sys,itertools,time,re,os; import gmk; from gmk import *; S=os.environ['S']
H='template <class T_> struct Vw_ : T_ {}; template <class T_> static inline Vw_<T_>* vw_(T_* p) { return (Vw_<T_>*)p; }\n'
KW=set('return if while for else sizeof const new delete'.split())
def body0(b):
  m=re.search(r'#include "wkc2.h"[^\n]*\n',b); return m.end() if m else 0
def sites(b):
  R=[]; st=body0(b)
  for m in re.finditer(r'(?<![\w.>])([A-Za-z_]\w*)(->|\.)(?=[A-Za-z_~])',b):
    if m.start()<st or m[1] in KW or b.rfind('\n#',0,m.start())==b.rfind('\n',0,m.start()): continue
    x='vw_(%s)->'%m[1] if m[2]=='->' else 'vw_(&%s)->'%m[1]
    R.append((m.start(),m.end(),x,m[1]+'@%d'%m.start()))
  # implicit this members inside member function bodies
  for m in re.finditer(r'(?<![\w.>&])(m_\w+|[dnc])\b(?!\s*[(\w])',b):
    if m.start()<st: continue
    pre=b[max(0,m.start()-14):m.start()]
    if re.search(r'(int|\*|char|u8|u16|u32|s16|float|hkV|V4|>|,|bool|hkBool) $',pre) or b[m.end():m.end()+1]=='(' or b[m.start()-1] in '"': continue
    R.append((m.start(),m.end(),'vw_(this)->'+m[1],'this.'+m[1]+'@%d'%m.start()))
  return R
def app(b,P):
  for s,e,n,_ in sorted(P,reverse=True): b=b[:s]+n+b[e:]
  k=body0(b); return b[:k]+H+b[k:]
def run(a,b,sec,mxp=400,verbose=True):
  init(a,b); T=gmk.TG; X=sites(b); E=time.time()+sec
  def g(P):
    if time.time()>E: return 9999
    try: O=O_(app(b,P)); return cnt(T,O) if O else 9999
    except Exception: return 9999
  with ThreadPoolExecutor(4) as p:
    r0=cnt(T,O_(b)); r1=list(p.map(g,[[x] for x in X])); ok=[k for k in range(len(X)) if r1[k]<9999]
    best=min([(r1[k],[X[k]]) for k in ok]+[(r0,[])],key=lambda z:z[0])
    ch=[k for k in ok if r1[k]!=r0] or []; oth=sorted(ch,key=lambda k:r1[k])[:28]
    J=[[X[i],X[j]] for i,j in itertools.combinations(oth,2)][:mxp]
    if best[0]: 
      for P,v in zip(J,p.map(g,J)):
        if v<best[0]: best=(v,P)
  return r0,best,len(X),len(ok),len(ch)
if __name__=='__main__':
  a,f=sys.argv[1:3]; sec=float(sys.argv[3]) if len(sys.argv)>3 else 60
  gmk.FL[:]=sys.argv[4:] or ['-O3','-fno-strict-aliasing','-fno-exceptions']
  b=open(f).read(); r0,best,n,k,c=run(a,b,sec); print(a,r0,'->',best[0],[p[3] for p in best[1]],'sites',n,k,c)
  if best[0]<r0: open(S+'/vwt_%s.cpp'%a,'w').write(app(b,best[1])); open(S+'/vwt.log','a').write('%s %d -> %d\n'%(a,r0,best[0]))
