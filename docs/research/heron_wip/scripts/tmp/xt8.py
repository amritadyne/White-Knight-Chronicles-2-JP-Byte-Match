import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('/tmp/claude-0/s/dc.cpp').read()
m=re.search(r'if \(s->k0 == 2\) s->k369 = 0;(.*?)\} else s->k8 = 3;',s)
Zs=['F4 z(0, 0, 0, 0); const float* q = z.a;','float z[4]; z[0] = 0; z[1] = 0; z[2] = 0; z[3] = 0; const float* q = z;','float z[4]; for (int i = 0; i < 4; i++) z[i] = 0; const float* q = z;']
Cs=['float* d = s->k76.a; for (int i = 0; i < 4; i++) *d++ = *q++;','float* d = s->k76.a; for (int i = 0; i < 4; i++, d++, q++) *d = *q;','float* d = s->k76.a; int i = 0; while (i < 4) { *d = *q; d++; q++; i++; }','float* d = s->k76.a; for (int i = 0; i < 4; i++) d[i] = q[i];','float* d = s->k76.a; for (u32 i = 0; i < 4; i++) d[i] = q[i];','float* d = (float*)(u32)s->k76.a; for (int i = 0; i < 4; i++) d[i] = q[i];','float* d = (float*)(u32)s->k76.a; for (int i = 0; i < 4; i++) *d++ = *q++;','float* d = s->k76.a; do { *d++ = *q++; } while (d != s->k76.a + 4);','float* d = s->k76.a; const float* e = q + 4; while (q != e) *d++ = *q++;','char* d = (char*)s->k76.a; for (int i = 0; i < 16; i += 4) *(float*)(d + i) = *(const float*)((const char*)q + i);','cp4(s->k76.a, q);','volatile float* d = s->k76.a; for (int i = 0; i < 4; i++) d[i] = q[i];','s->k76.a[0] = q[0]; s->k76.a[1] = q[1]; s->k76.a[2] = q[2]; s->k76.a[3] = q[3];','__builtin_memcpy(&s->k76, q, 16);']
R=[]
for z in Zs:
  for c in Cs:
    for e in (' s->k0 = 0; s->k8 = 0; ',' s->k8 = 0; s->k0 = 0; '):
      R.append((ns(s.replace(m[1],' { '+z+' '+c+' }'+e)),z[:25],c,e))
R.sort(); 
for r in R[:8]: print(r)
z=[r for r in R][0]
