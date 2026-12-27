from alt import *
import bat,itertools
s=open(S+'/keep/hz_00af875c.cpp').read()
LV='__builtin_altivec_stvx((__vector signed int)__builtin_altivec_lvx(%s, (void*)%s), %s, (void*)%s);'
m=re.search(r'(int|u32) i = 0; i != (.*?); i\+\+\) \{ It3\* q = &D\[i\]; const It3\* r = &R\[i\]; (.*?) \}',s); print(m and m[0][:80]); 
L=[LV%x for x in [('0','&r->v[0]','0','&q->v[0]'),('16','&r->v[0]','0','&q->v[1]'),('0','&r->v[2]','0','&q->v[2]')]]
P=['q->a = r->a;','q->b = r->b;']+L
V=[]
QR=['It3* q = &D[i]; const It3* r = &R[i];','const It3* r = &R[i]; It3* q = &D[i];','It3* q = &i[D]; const It3* r = &i[R];','const It3* r = i + R; It3* q = i + D;','It3* q = (It3*)(i * 64 + (u32)D); const It3* r = (const It3*)(i * 64 + (u32)R);','const It3* r = (const It3*)(i * 64 + (u32)R); It3* q = (It3*)(i * 64 + (u32)D);']
for p in ((2,3,0,1,4),(2,3,4,0,1),(0,2,3,1,4),(2,0,3,1,4),(0,1,2,3,4)):
 for qr in QR:
  for w in (0,1):
   z=s.replace(m[0],'%s i = 0; i != %s; i++) { %s %s }'%(m[1],m[2],qr,' '.join(P[k] for k in p)))
   if w: z=re.sub(r'(It3\* D = [^;]*;)\s*(const It3\* R = [^;]*;)',r'\2 \1',z) if z.index('It3* D =')<z.index('It3* R =') else re.sub(r'(const It3\* R = [^;]*;)\s*(It3\* D = [^;]*;)',r'\2 \1',z)
   V.append(z)
r,D=bat.score('00af875c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00af875c',D[o[0][1]],1100); open(S+'/keep/hz_00af875c.cpp','w').write(V[o[0][1]])
