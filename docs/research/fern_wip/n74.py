from n65 import *
s=open(S+'/bdm_hi.cpp').read(); J=[]
i=s.index('extern "C" int fn_00bde764'); H,b=s[:i],s[i:]
a0=re.search(r'(u32 w; )?Cf y; Cf z = y;.*?p->a_ = \(Ob\*\)m;',b)[0]; print(b)
WP=['Cf y; Cf z = y; W; M','Cf y; W; Cf z = y; M','W; Cf y; Cf z = y; M']
M=['void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); p->a_ = (Ob*)m;','p->a_ = (Ob*)fn_0002baf8(208, K(10)); if (p->a_) ct(p->a_, &z, w);','Ob* m = (Ob*)fn_0002baf8(208, K(10)); if (m) { ct(m, &z, w); p->a_ = m; } else p->a_ = 0;','void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); p->a_ = (Ob*)m; ']
HD=['P* p = q; P* p2 = p; long long h = (u32)p;','P* p = q; long long h = (u32)q;','P* p = q; long long h = (long long)q;','P* p = q; Pb* t = q; long long h = (u32)t;','P* p = q; u32 h = (u32)q;','long long h = (u32)q; P* p = q;','long long h = (u32)q; P* p = (P*)(u32)h;']
TH=['p','q','((P*)(u32)h)','((P*)(int)p)']
print(HD[0] in b)
for hn in ('hi','ho','hx'):
  for wi,w in enumerate(WP):
    for mi,m in enumerate(M[:3]):
      for di,d in enumerate(HD):
        for ti,t_ in enumerate(TH):
          for ip in ('p','q'):
            y=b.replace(a0,w.replace('W;','void* w = (void*)c->w;').replace('M',m)).replace(HD[0],d).replace('hi(p)',('!' if hn=='hx' else '')+hn+'('+t_+')').replace('p->Pb::init',ip+'->Pb::init')
            J.append((H+y,(hn,wi,mi,di,ti,ip)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
for z,vs in enumerate((('hi','ho','hx'),range(3),range(3),range(7),range(4),'pq')): print(z,[[r for r in R if r[1][z]==v][0][:2] for v in vs])
open(S+'/bdk.cpp','w').write(J[R[0][2]][0])
