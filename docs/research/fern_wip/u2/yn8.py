from alt import *
import bat,itertools
s=open(S+'/keep/hz_00af875c.cpp').read(); V=[]
i=s.index('struct Vx'); j=s.index('struct It3'); 
rest=s[j:]; rest=rest[rest.index('\n')+1:]
C=re.search(r'const It3\* r = [^;]*; (.*?) \}',rest); full=C[1]
TY=['struct __attribute__((aligned(16))) Fv { float f[4]; };','struct __attribute__((aligned(16))) Fv { __vector float f; };','struct __attribute__((aligned(16))) Fv { u64 f[2]; };']
for ty in TY:
 for m2 in ('struct __attribute__((aligned(16))) M2 { Fv a, b; };','struct __attribute__((aligned(16))) M2 { float f[8]; };','struct __attribute__((aligned(16))) M2 { Fv a[2]; };'):
  for hd in ('int h[2];','int a, b;'):
   for op in (0,1,2):
    st=ty+' '+m2+' struct It3 { %s M2 m; Fv v; };\n'%hd
    H='q->h[0] = r->h[0]; q->h[1] = r->h[1];' if 'h[' in hd else 'q->a = r->a; q->b = r->b;'
    b=[H+' q->m = r->m; q->v = r->v;','q->m = r->m; '+H+' q->v = r->v;','*q = *r;'][op]
    V.append(s[:i]+st+rest.replace(full,b))
r,D=bat.score('00af875c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00af875c',D[o[0][1]],1100); open(S+'/keep/hy_00af875c.cpp','w').write(V[o[0][1]])
