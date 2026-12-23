from h33 import *
V=open(os.environ['S']+'/h46.py').read().split("V='''")[1].split("'''")[0]
Z='VF4(0.0f)'
zz=f'v->x({Z}); v->y({Z}); v->z({Z});'
D={'ba':('struct M { char p[12]; char b[1]; };','M* q','*(float*)&a->q->b[i * 16 + 3056 + KK * 4]'),
'bb':('struct M { char p[12]; char b[5000]; };','M* q','*(float*)&a->q->b[(i + 191) * 16 + KK * 4]'),
'bc':('struct M { char p[12]; char b[5000]; };','M* q','*(float*)(a->q->b + (int)(i * 16 + 3056 + KK * 4))'),
'bd':('struct M { char p[12]; char b[5000]; };','M* q','*(float*)(a->q->b + (int)(((u32)i << 4) + (3056 + KK * 4)))'),
'be':('struct M { char p[12]; float f; };','M* q','((M*)((char*)a->q + (int)(((u32)i << 4) + (3056 + KK * 4))))->f'),
'aw':('struct Q4 { float v[4]; } __attribute__((aligned(16))); struct M { char p[3056]; Q4 m[8]; };','M* q','a->q->m[i].v[KK + 3]'),
'aq':('struct Q4 { float v[4]; } __attribute__((aligned(16))); struct M { char p[3056]; Q4 m[8]; };','M* q','(a->q->m[i].v + KK)[3]'),
'ax':('struct Q4 { float x, y, z, w; } __attribute__((aligned(16))); struct M { char p[3056]; Q4 m[8]; };','M* q','(&a->q->m[i].x)[KK + 3]'),
'av':('struct M { char p[3056]; V2 m[8]; };','M* q','((float*)&a->q->m[i])[KK + 3]'),
'au':('struct M { char p[3056]; union { vf4 v; float f[4]; } m[8]; };','M* q','a->q->m[i].f[KK + 3]'),}
T={}
for dn,(d,q,e) in D.items():
  for idx in ('u32','int'):
    g=lambda k:e.replace('KK',str(k))
    s=' '.join(f'((float*)v)[{k}] = {g(k)};' for k in range(3))
    T[dn+idx]=H+'}\n'+V.replace('struct A { int p; char* q; };',d+' struct A { int p; '+q+'; };')+'extern "C" {\n'+f'void fn_00410238(A* a, {idx} i, V2* v) {{ if (!a->q || (u32)i > 3) {{ {zz} return; }} {s} }}\n}}\n'
if __name__=='__main__': go(0x410238,T,10)
