from k3 import *
import os
S=os.environ['S']
print('-----')
VT={'v':'typedef __vector float V4;','s':'struct V4 { __vector float v; };','c':'struct V4 { __vector float v; V4() { } V4(const V4& o) : v(o.v) { } V4& operator=(const V4& o) { v = o.v; return *this; } };','u':'struct V4 { __vector float v; V4() { } V4(const V4& o) { v = o.v; } void operator=(const V4& o) { v = o.v; } };'}
MT={'p':'struct M { V4 b, c; };','o':'struct M { V4 b, c; M& operator=(const M& o) { b = o.b; c = o.c; return *this; } };','q':'struct M { V4 b, c; void operator=(const M& o) { V4 t = o.b; b = t; V4 u = o.c; c = u; } };','a':'struct M { V4 v[2]; void operator=(const M& o) { v[0] = o.v[0]; v[1] = o.v[1]; } };','l':'struct M { V4 v[2]; void operator=(const M& o) { for (int i = 0; i < 2; ++i) v[i] = o.v[i]; } };'}
QT={'p':'struct Q { V4 a; M m; u32 d; };','o':'struct Q { V4 a; M m; u32 d; void operator=(const Q& o) { a = o.a; d = o.d; m = o.m; } };','o2':'struct Q { V4 a; M m; u32 d; void operator=(const Q& o) { d = o.d; a = o.a; m = o.m; } };','o3':'struct Q { V4 a; M m; u32 d; void operator=(const Q& o) { a = o.a; m = o.m; d = o.d; } };'}
RT_={'p':('struct Rec { u32 k; Q q; u32 f0, f1, f2, f3, f4, f5; };','*o = *r;'),'w':('struct Rec { u32 k; Q q; u32 f0, f1, f2, f3, f4, f5; };','o->k = r->k; o->q = r->q; o->f0 = r->f0; o->f1 = r->f1; o->f2 = r->f2; o->f3 = r->f3; o->f4 = r->f4; o->f5 = r->f5;'),'f':('struct F { u32 f0, f1, f2, f3, f4, f5; };\nstruct Rec { u32 k; Q q; F f; };','o->k = r->k; o->q = r->q; o->f = r->f;'),'g':('struct F { u32 f0, f1, f2, f3; };\nstruct Rec { u32 k; Q q; F f; u32 f4, f5; };','*o = *r;'),'oo':('struct Rec { u32 k; Q q; u32 f0, f1, f2, f3, f4, f5; void operator=(const Rec& o) { k = o.k; q = o.q; f0 = o.f0; f1 = o.f1; f2 = o.f2; f3 = o.f3; f4 = o.f4; f5 = o.f5; } };','*o = *r;')}
GT='const Rec* r = &a[x]; '
BD=[]
for t in ('if (i >= F9(k)) return 0; ','if (F9(k) <= i) return 0; ','u16 n = F9(k); if (n <= i) return 0; ','if (!(i < F9(k))) return 0; '):
  for u in ('u16 x = F8(k) + i; if (cnt <= x) return 0; ','u16 x = i + F8(k); if (cnt <= x) return 0; ','u16 x = F8(k) + i; if (x >= cnt) return 0; '):
    for w in ('const Rec* r = &a[x]; if (!a) return 0; CP return 1;','const Rec* r = at(x); if (!a) return 0; CP return 1;','const Rec& r_ = a[x]; const Rec* r = &r_; if (!a) return 0; CP return 1;','return cp(o, a, x);','if (!a) return 0; const Rec* r = a + x; CP return 1;'):
      BD.append(t+u+w)
VT={k:VT[k] for k in 'vs'}; MT={k:MT[k] for k in 'aol'}; QT={k:QT[k] for k in ('p','o')}; RT_={k:RT_[k] for k in ('w','oo')}
fs=[];nm=[]
for v,m,q,rr,b in itertools.product(VT,MT,QT,RT_,range(len(BD))):
    if v=='v' and 0: continue
    s,cp=RT_[rr]
    x='extern "C" { u16 fn_000b9700(void*); u16 fn_000b96f8(void*); }\n'+'\n'.join((VT[v],MT[m],QT[q],s))+'\nstruct P { u32 v; u32 ff; u32 cnt; int tag; Rec* a; const Rec* at(u32 x) const { return &a[x]; } static int cp(Rec* o, const Rec* a, u32 x) { const Rec* r = &a[x]; if (!a) return 0; CQ return 1; } int go(void* k, u16 i, Rec* o) const { '+BD[b].replace('CP',cp)+' } };\nextern "C" int @(P* p, void* k, u16 i, Rec* o) { return p->go(k, i, o); }\n'
    fs.append(x.replace('CQ',cp).replace('F9','fn_000b9700').replace('F8','fn_000b96f8')); nm.append((v,m,q,rr,b))
r=G('00bdd734',fs,D=60,th=2); print(nm[r[1]])
if r[0]==0: open(S+'/q3/sg_00bdd734.cpp','w').write('// Pool of 112-byte records: copies out the i-th record of a key.\n'+r[3])

for r in r[2] if 0 else []: print(r)
