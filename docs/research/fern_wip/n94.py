import os,itertools,swd,bat,re
from multiprocessing.pool import ThreadPool
S=os.environ['S']; pool=ThreadPool(3)
def run(a,sy,J,fl,ext=''):
    T=bat.target(a)
    def g(t):
        k,(x,n)=t; q=swd.compf(sy,k,x,fl); return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
    R=sorted(pool.map(g,list(enumerate(J))),key=lambda r:(r[0],r[2])); print(a,len(J),R[:3],sum(r[0]==9999 for r in R),swd.ERR[-1:] if R[0][0]==9999 else '')
    open(S+'/x7_%s.cpp'%a,'w').write(J[R[0][2]][0]); return R
# a5dabc
J=[]
for r in itertools.product(('int','u32','void*','bool'),repeat=3):
  for f in range(3):
    h='#include "wkc2.h"\nextern "C" { %s fn_00a4163c(void*, char*); %s fn_00a4176c(void*, char*); %s fn_00a4189c(void*, char*); }\n'%r
    for c in itertools.product(('','(int)'),repeat=2):
      e=['%sfn_00a4163c(h, o + 0)'%'','%sfn_00a4176c(h, o + 4)'%c[0],'fn_00a4163c(h, o + 8)','%sfn_00a4189c(h, o + 12)'%c[1]]
      b=['if (%s) return 0; return -21;'%' && '.join(e),' '.join('if (!%s) return -21;'%x for x in e)+' return 0;','if (!%s) return -21; return 0;'%' || !'.join(e)][f]
      J.append((h+'int f_00a5dabc(void* h, char* o) { '+b+' }\n',(r,f,c)))
run('00a5dabc','_Z10f_00a5dabcPvPc',J,['-O2'])
s=open('src/game/hk3_00fd4258.cpp').read().split('// as')[0].replace('00fd4258','00fd4578')
run('00fd4578','_ZN11Se_00fd45781rEi',[(s.replace('m_0 = m_0 + n;',v),v) for v in ('m_0 = n + m_0;','m_0 += n;','int t = n; m_0 = t + m_0;','int v = m_0; v += n; m_0 = v;','int v = n; v += m_0; m_0 = v;','int v = m_0; m_0 = n + v;')],['-O3','-fno-strict-aliasing','-fno-exceptions'])
s=open(S+'/x6.cpp').read(); J=[]
b0='Pl_00b2b1b0* p = *pp; T_00b2b1b0* t = &p->at(p->fi(h));'
print(b0 in s)
for v in (b0,'Pl_00b2b1b0* p = *pp; u32 k = p->fi(h); T_00b2b1b0* t = &p->at(k);','T_00b2b1b0* t = &(*pp)->at((*pp)->fi(h));','Pl_00b2b1b0& p = **pp; T_00b2b1b0* t = &p.at(p.fi(h));','u32 h2 = h; Pl_00b2b1b0* p = *pp; T_00b2b1b0* t = &p->at(p->fi(h2));','Pl_00b2b1b0* const p = pp[0]; T_00b2b1b0& r = p->at(p->fi(h)); T_00b2b1b0* t = &r;'):
  for w in ('Pl_00b2b1b0** pp','Pl_00b2b1b0*& pq','Hd& hh'):
    x=s.replace(b0,v)
    if w[0]=='H': x=x.replace('Pl_00b2b1b0** pp',w).replace('*pp','hh.p').replace('pp[0]','hh.p').replace('void f_','struct Hd { Pl_00b2b1b0* p; };\nvoid f_')
    elif '&' in w: x=x.replace('Pl_00b2b1b0** pp',w).replace('**pp','*pq').replace('*pp','pq').replace('pp[0]','pq')
    x=re.sub(r'void f_00b2b1b0\(','extern "C" void fn_00b2b1b0(',x)
    J.append((x,(v,w)))
run('00b2b1b0','fn_00b2b1b0',J,['-O3'])
s=open('src/game/hkpCharacterProxy_phantomRemoved.cpp').read(); J=[]
s=s.replace('00ef6640','00ef67e8').replace('(char*)t + 12','(char*)t + 8').replace('int y[3]; hkArray<hkpPhantom*>','hkArray<hkpPhantom*>').replace('type == 2','type == 1')
for a in ('hkGetPhantom(m[i].bodyB) == p','p == hkGetPhantom(m[i].bodyB)'):
  for fn in ('return c->bp.type == 1 ? static_cast<hkpPhantom*>(c->getOwner()) : 0;','if (c->bp.type == 1) return static_cast<hkpPhantom*>(c->getOwner()); return 0;','if (c->bp.type != 1) return 0; return static_cast<hkpPhantom*>(c->getOwner());'):
    for l in ('n--; d[i] = d[n];','--n; d[i] = d[n];','int k = --n; d[i] = d[k];'):
      for w in ('return (char*)this + ownerOffset;','return ownerOffset + (char*)this;'):
        x=s.replace('hkGetPhantom(m[i].bodyB) == p',a).replace('return c->bp.type == 1 ? static_cast<hkpPhantom*>(c->getOwner()) : 0;',fn).replace('n--; d[i] = d[n];',l).replace('return (char*)this + ownerOffset;',w)
        J.append((x,(a[:4],fn[:30],l,w[:20])))
run('00ef67e8','fn_00ef67e8',J,['-O3','-fno-strict-aliasing','-fno-exceptions'])
