from k3 import *
import os
S=os.environ['S']
print('-----')
MT=['struct M { V4 v[2]; void operator=(const M& o) { v[0] = o.v[0]; v[1] = o.v[1]; } };','struct M { V4 b, c; void operator=(const M& o) { b = o.b; c = o.c; } };']
QT=['struct Q { V4 a; M m; u32 d; };','struct Q { V4 a; M m; u32 d; void operator=(const Q& o) { a = o.a; d = o.d; m = o.m; } };','struct Q { V4 a; M m; u32 d; void operator=(const Q& o) { a = o.a; m = o.m; d = o.d; } };']
RT=[('struct Rec { u32 k; Q q; u32 f0, f1, f2, f3, f4, f5; };','*o = *r;'),('struct Rec { u32 k; Q q; u32 f0, f1, f2, f3, f4, f5; };','o->k = r->k; o->q = r->q; o->f0 = r->f0; o->f1 = r->f1; o->f2 = r->f2; o->f3 = r->f3; o->f4 = r->f4; o->f5 = r->f5;'),('struct F { u32 f0, f1, f2, f3; };\nstruct Rec { u32 k; Q q; F f; u32 f4, f5; };','*o = *r;'),('struct F { u32 f0, f1, f2; };\nstruct Rec { u32 k; Q q; F f; F g; };','*o = *r;'),('struct F { u32 f0, f1, f2, f3, f4; };\nstruct Rec { u32 k; Q q; F f; u32 g; };','*o = *r;'),('struct F { u32 f0; u32 f1[4]; };\nstruct Rec { u32 k; Q q; F f; u32 g; };','*o = *r;'),('struct F { float f0, f1, f2, f3, f4, f5; };\nstruct Rec { u32 k; Q q; F f; };','*o = *r;'),('struct F { u32 f0, f1, f2, f3; };\nstruct Rec { u32 k; Q q; u32 z; F f; u32 f5; };','*o = *r;'),('struct F { u32 f0, f1, f2, f3; };\nstruct Rec { u32 k; Q q; u32 z, z2; F f; };','*o = *r;')]
BD=[]
for t in ('if (F9(k) <= i) return RR; ','if (i >= F9(k)) return RR; ','if (F9(k) > i) ; else return RR; '):
  for u in ('u16 x = F8(k) + i; if (cnt <= x) return RR; ','u16 x = F8(k) + i; if (!(cnt > x)) return RR; '):
    for w in ('const Rec* r = &a[x]; if (!a) return RR; CP return 1;','return cp(o, a, x);','if (!a) return RR; const Rec& r_ = a[x]; const Rec* r = &r_; CP return 1;'):
      BD.append((t+u+w,0))
      if w[0]=='c': BD.append((t+u+w,1))
BD+=[('int z = 0; if (F9(k) > i) { u16 x = F8(k) + i; if (cnt > x) { const Rec* r = &a[x]; if (a) { CP z = 1; } } } return z;',0),('if (F9(k) > i) { u16 x = F8(k) + i; if (cnt > x) { const Rec* r = &a[x]; if (a) { CP return 1; } } } return 0;',0)]
fs=[];nm=[]
for m,q,rr,(b,vv),ty in itertools.product(MT,QT,RT,BD,('int','bool')):
    s,cp=rr
    x='extern "C" { u16 fn_000b9700(void*); u16 fn_000b96f8(void*); }\ntypedef __vector float V4;\n'+'\n'.join((m,q,s))+'\nstruct P { u32 v; u32 ff; u32 cnt; int tag; Rec* a; static TY cp(Rec* o, const Rec* a, u32 x) { const Rec* r = &a[x]; if (!a) return 0; CQ return 1; } TY go(void* k, u16 i, Rec* o) const { '+b.replace('CP',cp).replace('RR','0')+' } };\nextern "C" TY @(P* p, void* k, u16 i, Rec* o) { return p->go(k, i, o); }\n'
    if vv: x=x.replace('const Rec* r = &a[x]; if (!a) return 0; CQ','CQ').replace('if (!a) return 0; ','')
    fs.append(x.replace('CQ',cp).replace('F9','fn_000b9700').replace('F8','fn_000b96f8').replace('TY',ty)); nm.append((MT.index(m),QT.index(q),RT.index(rr),BD.index((b,vv)),ty))
ix=[k for k in range(len(fs)) if nm[k][2]==1 and nm[k][4]=='int']
r=G('00bdd734',[fs[k] for k in ix],D=70,th=3); print(nm[ix[r[1]]])
import sys; sys.exit()
