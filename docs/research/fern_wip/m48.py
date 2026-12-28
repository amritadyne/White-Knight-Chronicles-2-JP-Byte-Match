from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
ST=['struct Q { V4 a, b, c; u32 d; };\nstruct Rec { u32 k; Q q; u32 f[6]; };','struct Q { V4 a, b, c; u32 d; };\nstruct Rec { u32 k; Q q; u32 f0, f1, f2, f3, f4, f5; };','struct Q { V4 a, b, c; u32 d; };\nstruct F { u32 f0, f1, f2, f3, f4, f5; };\nstruct Rec { u32 k; Q q; F f; };','struct Q { V4 a, b, c; u32 d; };\nstruct F { u32 f0, f1, f2, f3, f4; };\nstruct Rec { u32 k; Q q; F f; u32 z; };']
VT=['typedef __vector float V4;','struct V4 { __vector float v; };','struct V4 { __vector float v; V4() { } V4(const V4& o) : v(o.v) { } V4& operator=(const V4& o) { v = o.v; return *this; } };','struct V4 { union { __vector float v; float f[4]; }; };']
CP=['*o = *r;','o->k = r->k; o->q = r->q; o->f = r->f;','o->k = r->k; o->q = r->q; o->f0 = r->f0; o->f1 = r->f1; o->f2 = r->f2; o->f3 = r->f3; o->f4 = r->f4; o->f5 = r->f5;','o->k = r->k; o->q.a = r->q.a; o->q.b = r->q.b; o->q.c = r->q.c; o->q.d = r->q.d; o->f0 = r->f0; o->f1 = r->f1; o->f2 = r->f2; o->f3 = r->f3; o->f4 = r->f4; o->f5 = r->f5;']
BD=['if (F9(k) <= i) return 0; u16 x = F8(k) + i; if (cnt <= x) return 0; if (!a) return 0; const Rec* r = &a[x]; CP return 1;','if (i < F9(k)) { u16 x = F8(k) + i; if (x < cnt) { const Rec* r = a + x; if (a) { CP return 1; } } } return 0;','if (F9(k) <= i) return 0; u16 x = F8(k) + i; if (x < cnt) { const Rec* r = &a[x]; if (a) { CP return 1; } } return 0;','if (i >= F9(k)) return 0; const Rec* r = get(F8(k) + i); if (!r) return 0; CP return 1;']
for s,v,c,b,rt,o in itertools.product(ST,VT,CP,BD,('int','bool'),('Rec*','Rec&')):
    if ' = r->f0' in c and 'u32 f0' not in s.split('Rec {')[1]: continue
    if 'o->f = r->f' in c and 'F f;' not in s: continue
    if 'r->f0' not in c and 0: continue
    x='extern "C" { u16 fn_000b9700(void*); u16 fn_000b96f8(void*); }\n'+v+'\n'+s+'\nstruct P { u32 v; u32 ff; u32 cnt; int tag; Rec* a; const Rec* get(u16 x) const { return x < cnt ? &a[x] : 0; } RT go(void* k, u16 i, Rec* o) const { '+b.replace('CP',c)+' } };\nextern "C" RT @(P* p, void* k, u16 i, Rec* o) { return p->go(k, i, o); }\n'
    fs.append(x.replace('RT',rt).replace('F9','fn_000b9700').replace('F8','fn_000b96f8'))
    if o=='Rec&': fs.pop()
r=G('00bdd734',fs,D=60,th=2); print(r[3][-900:])
if r[0]==0: open(S+'/q3/sg_00bdd734.cpp','w').write('// Pool of 112-byte records: copies out the i-th record of a key.\n'+r[3])
