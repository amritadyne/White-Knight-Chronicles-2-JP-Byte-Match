import o4x; from o4x import *
OX=dict(C); C.clear()
for a in ('00ef6640','00ef67e8'):
  C[a]=[(l+k,s.replace('struct Pr { int c, d; X* x; int e; };\nstruct R { vf a, b; Pr p; R&',r)) for l,s in o4v.OV_[a][:1] for k,r in (('v','struct Pr { int c; float d; X* x; u16 e, f; };\nstruct R { vf a, b; Pr p; R&'),('w','struct Pr { union { int c; float f; }; int d; X* x; int e; };\nstruct R { vf a, b; Pr p; R&'),('x','struct Pr { int c, d; X* x; int e : 16; int f : 16; };\nstruct R { vf a, b; Pr p; R&'),('y','struct Pr { u8 c[4]; int d; X* x; int e; };\nstruct R { vf a, b; Pr p; R&'))]
s=OX['00af4fd4'][0][1]; i=s.index('o->k = d->k;'); j=s.index('if (d->g) d->g')
s=s.replace('int fn_00af4fd4','u32 fn_00af4fd4').replace('int r = 0;','u32 r = 0;')
C['00af4fd4']=[]
for k,z in enumerate(('o->c = d->k3; o->a = d->k0; o->d = d->k2; o->z[2] = 0; o->z[3] = 0; o->b = d->k1; o->z[4] = 0; o->z[0] = 0; o->z[1] = 0; ','o->c = d->k3; o->a = d->k0; o->d = d->k2; o->b = d->k1; o->z[2] = 0; o->z[3] = 0; o->z[4] = 0; o->z[0] = 0; o->z[1] = 0; ','o->a = d->k0; o->b = d->k1; o->c = d->k3; o->d = d->k2; __builtin_memset(o->z, 0, 20); ','o->a = d->k0; o->c = d->k3; o->b = d->k1; o->d = d->k2; o->z[4] = 0; o->z[0] = 0; o->z[1] = 0; o->z[2] = 0; o->z[3] = 0; ')):
  t=OW['00af4fd4'][0][1]; i=t.index('o->c = d->k3;'); j=t.index('if (d->g) d->g')
  C['00af4fd4'].append((str(k),(t[:i]+z+t[j:]).replace('int fn_00af4fd4','u32 fn_00af4fd4').replace('int r = 0;','u32 r = 0;')))
  C['00af4fd4'].append((str(k)+'f',C['00af4fd4'][-1][1].replace('struct O { int a, b, c, d; int z[5]; };','struct O { int a, b, c; void* d; int z[2]; void* y; float g; int h; };').replace('o->z[2]','o->y').replace('o->z[3]','o->g').replace('o->z[4]','o->h').replace('k1, k2, k3;','k1; void* k2; int k3;')))
pre=OW['00f9e138'][0][1].split('extern "C" void fn')[0]
pre=pre.replace(W,W+'#include "wkc2_ppu.h"\n') if 'ppu.h' not in pre else pre
C['00f9e138']=[(f'{i}{j}{k}',pre+f'extern "C" void fn_00f9e138(int n, Hk<V>* p, Hk<float>* o) {{ o->rs(n + 1); (*o)[0] = 0.0f; for (int i = 0; i < n; i++) {{ {b} }} for (int i = 1; i < n; i++) (*o)[i] {dv}; (*o)[n] = 1.0f; }}\n// as .fn_00f9e138 00f9e138\n') for i,b in enumerate(('float* q = &(*o)[i]; const V* v = &(*p)[i]; q[1] = q[0] + ln(v[0], v[1]);','float* q = &(*o)[i]; q[1] = q[0] + ln((*p)[i], (*p)[i + 1]);','const V* v = &(*p)[i]; (*o)[i + 1] = (*o)[i] + ln(v[0], v[1]);','const V& a = (*p)[i]; const V& b = (*p)[i + 1]; float l = ln(a, b); float* q = o->d + i; q[1] = q[0] + l;')) for j,dv in enumerate(('/= (*o)[n]',)) for k in (0,)]
C['00f9e138']+=[(l+'s',s.replace('float x = b.x - a.x, y = b.y - a.y, z = b.z - a.z, w = b.w - a.w; return __fsqrts(x * x + y * y + z * z + w * w);','float x = a.x - b.x, y = a.y - b.y, z = a.z - b.z, w = a.w - b.w; return __fsqrts(x * x + y * y + z * z + w * w);').replace('ln((*p)[i], (*p)[i + 1])','ln((*p)[i + 1], (*p)[i])').replace('ln(v[0], v[1])','ln(v[1], v[0])').replace('ln(a, b)','ln(b, a)')) for l,s in C['00f9e138']]
C['00fce0c8']=[(l+'u',s.replace('M* t, const char* k, int v','M* t, u32 k, int v').replace('hs(k)','hs((const char*)k)').replace('57644(k,','57644((const char*)k,')) for l,s in OX['00fce0c8']]
C['00fce0c8']+=[(l+'i',s.replace('0 && k[j]','0')) for l,s in OX['00fce0c8'] if l[1] in 'ab']
C['00f9df88']=OX['00f9df88'][:1]+[('b',OX['00f9df88'][0][1].replace('for (int i = n; i > 0; i--) { if','for (int i = n - 1; i >= 0; i--) { if').replace('(*k)[i - 1] != (*k)[i]','(*k)[i] != (*k)[i + 1]').replace('(*k)[j] = (*k)[i];','(*k)[j] = (*k)[i + 1];'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,70)
    except Exception as e: print(a,'EXC',str(e)[:200])
