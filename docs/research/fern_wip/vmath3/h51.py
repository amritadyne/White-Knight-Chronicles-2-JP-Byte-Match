from h33 import *
import h46
V=h46.V.replace('struct A { int p; char* q; };','')
Z='VF4(0.0f)'
zz=f'v->x({Z}); v->y({Z}); v->z({Z});'
T={}
for dn,(d,q,e) in {'t':('struct F1 { float f; char p[12]; }; struct M { char p[3068]; F1 m[8]; };','M* q','(&a->q->m[i].f)[KK]'),
'm2':('struct F4 { float x, y, z, w; }; struct M { char p[12]; F4 m[200]; };','M* q','(&a->q->m[i + 191].x)[KK]'),
'm3':('struct F4 { float x[4]; }; struct M { char p[12]; F4 m[200]; };','M* q','a->q->m[i + 191].x[KK]'),
'm4':('struct M { char p[12]; float m[200][4]; };','M* q','a->q->m[i + 191][KK]'),
'm5':('struct M { char p[12]; F4 m[200]; };','M* q','a->q->m[i + 191].xyzw'),
'm6':('struct M { char p[3068]; struct { float x, y, z, w; } m[4]; };','M* q','a->q->m[i].xyzw'),
'm7':('struct M { char p[3056]; struct { float x, y, z, w; } m[4]; };','M* q','(&a->q->m[i].xyzw)[3]'),
'm8':('struct M { char p[3068]; float x, y, z, w; };','M* q','((M*)((char*)a->q + (int)i * 16))->xyzw'),
'm9':('struct S3 { int a, b, c; float x, y, z; int d, e; }; struct M { char p[3056]; };','M* q','*(float*)((char*)&((vf4*)a->q)[(int)i + 191] + 12 + KK * 4)'),
'ma':('struct S3 { char p[12]; float x[1]; }; struct M { char p[3056]; };','M* q','((S3*)&((char*)a->q)[(int)(i * 16 + 3056 + KK * 4)])->x[0]'),
'mc':('struct S3 { char p[12]; float x[1]; }; struct M { char p[8]; };','M* q','((S3*)&((char*)a->q)[(int)(i * 16)])->x[764 + KK]')}.items():
  if dn=='m5': d='struct F4 { float x, y, z, w; }; '+d
  for idx in ('u32','int'):
    g=lambda k:e.replace('xyzw','xyzw'[k]).replace('KK',str(k))
    s=' '.join(f'((float*)v)[{k}] = {g(k)};' for k in range(3))
    T[dn+idx]=H+'}\n'+V+d+' struct A { int p; '+q+'; };\nextern "C" {\n'+f'void fn_00410238(A* a, {idx} i, V2* v) {{ if (!a->q || (u32)i > 3) {{ {zz} return; }} {s} }}\n}}\n'
go(0x410238,T,24)
open('build/try/ke/w6.cpp','w').write(T['m6int'])
