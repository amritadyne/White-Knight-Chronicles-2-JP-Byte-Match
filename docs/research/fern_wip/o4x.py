import o4w; from o4w import *
OW=dict(C); C.clear()
s=OW['00f82b80'][0][1]
C['00f82b80']=[(k,s.replace(x,y)) for k,x,y in (('a','const vf* P, vf* o','const Vh* P, vf* o'),('b','const vf* P, vf* o','const Vh* P, Vh* o'))]
C['00f82b80']=[(l,t.replace('extern "C" void fn','struct Vh { vf v; void am(float f, const Vh& b) { union { vf v; float f[4]; } w; w.f[0] = f; v = vec_madd(b.v, vec_splat(w.v, 0), v); } void am2(const Vh& b, float f) { am(f, b); } };\nextern "C" void fn')) for l,t in C['00f82b80']]
C['00f82b80']=[(l+k,t.split('vf v = (vf)')[0]+z) for l,t in C['00f82b80'] for k,z in (('1','Vh v; v.v = (vf){0, 0, 0, 0}; for (int i = 0; i <= p; i++) v.am(N[i], P[i]); *(vf*)o = v.v; }\n// as .fn_00f82b80 00f82b80\n'),('2','Vh v; v.v = (vf){0, 0, 0, 0}; for (int i = 0; i < p + 1; i++) v.am(N[i], P[i]); *(vf*)o = v.v; }\n// as .fn_00f82b80 00f82b80\n'),('3','vf v = (vf){0, 0, 0, 0}; for (int i = 0; i <= p; i++) { const vf* q = (const vf*)P + i; union { vf v; float f[4]; } w; w.f[0] = N[i]; v = vec_madd(*q, vec_splat(w.v, 0), v); } *(vf*)o = v; }\n// as .fn_00f82b80 00f82b80\n'))]
for a in ('00e899b0','00e89ca8'):
  C[a]=[(str(i),W+TL+RR+HK1+'struct E { int z; Hk<u16> a; };\nstruct V4 { int z[4]; };\n'+h+'struct stub_B { virtual ~stub_B(); int z[39]; };\nstruct T : stub_B { Hk<V4> a; %s int n; int m; E* d; virtual ~T(); };\nT::~T() { %s fn_00c90708(tls_00bdd1b0_0.f_0, d); }\n// as ._ZN1TD1Ev '%(m,b)+a+'\n') for b in ('for (int i = 0; i < n; i++) d[i].~E();','for (int i = 0; i < n; i++) { E& e = d[i]; e.~E(); }') for i,(h,m) in enumerate((('','Hk<int> b[3];'),('struct K { Hk<int> a, b, c; };\n','K k;'),('struct K { Hk<int> a[3]; };\n','K k;'),('struct K { Hk<int> a, b, c; ~K() {} };\n','K k;')))]
C['00f9e138']=[(l,s.replace('__fsqrts(','__fsqrts(').replace(W,W+'#include "wkc2_ppu.h"\n')) for l,s in OW['00f9e138']]
pre=OW['00f9df88'][0][1].split('extern "C" int fn')[0]
CN='static inline int cnt(Hk<float>* t, int n) { int k = %s; for (int i = 0; i < n; i++) { if (%s) k++; } return k%s; }\n'
C['00f9df88']=[(f'{i}{j}{k}',pre+CN%(a,c,b)+f'extern "C" int fn_00f9df88(Hk<float>* k, int n) {{ int c = cnt(k, n); int j = n + c; {rs} for (int i = n; i > 0; i--) {{ {lb} }} return c - 2; }}\n// as .fn_00f9df88 00f9df88\n') for i,(a,b) in enumerate(((0,' + 1'),(1,''))) for j,c in enumerate(('(*t)[i] != (*t)[i + 1]','(*t)[i + 1] != (*t)[i]')) for k,(rs,lb) in enumerate((('k->rs(j + 1);','if ((*k)[i - 1] != (*k)[i]) { (*k)[j] = (*k)[i]; j--; } (*k)[j] = (*k)[i]; j--;'),('k->rs(j + 1);','if ((*k)[i - 1] != (*k)[i]) (*k)[j--] = (*k)[i]; (*k)[j--] = (*k)[i];')))]
s=OW['00fce0c8'][0][1]
C['00fce0c8']=[]
for l,s in OW['00fce0c8']:
  for k,h in (('a','static inline u32 hs(const char* k) { int h = 0; for (int j = 0; k[j]; j++) h = 31 * h + k[j]; return h & 0x7fffffff; }\n'),('b','static inline u32 hs(const char* k) { int h = 0; for (int j = 0; k[j] != 0; j++) h = 31 * h + k[j]; return h & 0x7fffffff; }\n'),('c','static inline int hs(const char* k) { u32 h = 0; for (; *k; k++) h = 31 * h + *k; return h & 0x7fffffff; }\n')):
    t=re.sub(r'u32 h = 0; for .*?int a = h & 0x7fffffff;','int a = hs(k);',s).replace('extern "C" void fn_00fce0c8',h+'extern "C" void fn_00fce0c8')
    C['00fce0c8'].append((l+k,t))
s=OW['00af4fd4'][0][1]
C['00af4fd4']=[(k,s.replace('struct O { int a, b, c, d; int z[5]; };','struct K4 { %s };\nstruct O { K4 k; int z[5]; };'%v).replace('int k0, k1, k2, k3; };','K4 k; };').replace('d->k0',t0).replace('o->c = d->k3; o->a = '+t0+'; o->b = d->k1; o->d = d->k2;','o->k = d->k;')) for k,v,t0 in (('a','int a, b, c, d;','d->k.a'),('b','int v[4];','d->k.v[0]'))]
C['00af4fd4']+=[(l+'m',s.replace('o->z[0] = 0; o->z[1] = 0; o->z[2] = 0; o->z[3] = 0; o->z[4] = 0;','__builtin_memset(o->z, 0, 20);')) for l,s in C['00af4fd4']]
LK='struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } };\nstruct Ma { int z[9]; int lim; FL f[8]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };'
C['00d32678']=[(l,s.replace(s[s.index('struct FL {'):s.index('struct M1 {')],LK+'\n').replace('rel(p, K)','rel(p, K, 7)')) for l,s in OW['00d32678']]
C['00d32678']+=[(l+'t',s.replace('f_0->rel(p, K, 7)','f_0->rel(p, K, 7)').replace('Ma* f_0;','void* f_0;').replace('tls_00bdd1b0_0.f_0->','((Ma*)tls_00bdd1b0_0.f_0)->')) for l,s in C['00d32678']]
for a in ('00ef6640','00ef67e8'):
  C[a]=[(l+k,s.replace('struct Pr { int c, d; X* x; int e; };\nstruct R { vf a, b; Pr p; R&',r).replace('.p.x','.p.x()')) for l,s in o4v.OU and [(l,s) for l,s in o4v.__dict__['OV_'][a]] for k,r in (('v','struct Pr { int v[4]; X* x() { return (X*)v[2]; } };\nstruct R { vf a, b; Pr p; R&'),)]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,40)
    except Exception as e: print(a,'EXC',str(e)[:200])
