from alt import *
import bat,itertools
s=open(S+'/keep/hz_00af875c.cpp').read(); V=[]
s=s.replace('struct It3 { int a, b; int pad[2]; Vx v[3]; };','struct It3 { int h[2]; int pad[2]; Vx v[3]; };').replace('q->a = r->a;','q->h[0] = r->h[0];').replace('q->b = r->b;','q->h[1] = r->h[1];')
LV='__builtin_altivec_stvx((__vector signed int)__builtin_altivec_lvx(%s, (void*)%s), %s, (void*)%s);'
C=re.search(r'const It3\* r = [^;]*; (.*?) \}',s); full=C[1]
m=re.search(r'q->h\[0\].*?r->h\[1\];',full)[0]; print(m)
H2=['q->h[0] = r->h[0]; q->h[1] = r->h[1];','*(int*)q = *(const int*)r; ((int*)q)[1] = ((const int*)r)[1];','for (int j = 0; j < 2; j++) q->h[j] = r->h[j];']
v0,v1,v2=[LV%x for x in [('0','&r->v[0]','0','&q->v[0]'),('16','&r->v[0]','0','&q->v[1]'),('0','&r->v[2]','0','&q->v[2]')]]
two=['__vector signed int x0 = (__vector signed int)__builtin_altivec_lvx(0, (void*)&r->v[0]); __builtin_altivec_stvx(x0, 0, (void*)&q->v[0]); __vector signed int x1 = (__vector signed int)__builtin_altivec_lvx(16, (void*)&r->v[0]); __builtin_altivec_stvx(x1, 0, (void*)&q->v[1]);','__vector signed int x0, x1; x0 = (__vector signed int)__builtin_altivec_lvx(0, (void*)&r->v[0]); x1 = (__vector signed int)__builtin_altivec_lvx(16, (void*)&r->v[0]); __builtin_altivec_stvx(x0, 0, (void*)&q->v[0]); __builtin_altivec_stvx(x1, 0, (void*)&q->v[1]);',v0+' '+v1]
for h in H2:
 for t in two:
  for body in (t+' '+h+' '+v2,h+' '+t+' '+v2,t+' '+v2+' '+h): V.append(s.replace(full,body))
n0=len(V)
for z in V[:n0]:
  m2=re.search(r'for \((u32|int) i = 0; i != (.*?); i\+\+\) \{ (.*?\br = [^;]*;)',z)
  V.append(z.replace(m2[0],'It3* q = (It3*)D; const It3* r = (const It3*)R; for (u32 i = 0; i != k; i++, q++, r++) {'))
  V.append(z.replace(m2[0],'for (u32 i = 0; i != k * 64; i += 64) { It3* q = (It3*)(i + (u32)D); const It3* r = (const It3*)(i + (u32)R);'))
r,D=bat.score('00af875c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00af875c',D[o[0][1]],1100); open(S+'/keep/hz_00af875c.cpp','w').write(V[o[0][1]])
