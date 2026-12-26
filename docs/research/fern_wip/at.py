import itertools,subprocess,re
H='#include "wkc2.h"\n#include <ppu_intrinsics.h>\nextern "C" { bool ok(void*); void g(void*); }\nstruct T { u32 z[114]; u32 n; bool b; };\n'
out=[H]; src={}
k=0
types=['u32','int']; 
lds=['{ O v = *p; __isync(); return v; }','{ O v = *(volatile O*)p; __isync(); return v; }','{ __isync(); O v = *p; __isync(); return v; }']
cass=['bool C(P p, O o, O n) { do { if ((O)__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }',
'bool C(P p, O o, O n) { O r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }',
'O C(P p, O o, O n) { O r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }',
'O C(P p, O o, O n) { O r; do { r = __lwarx(p); if (r != o) return r; } while (__stwcx(p, n) == 0); return o; }',
'O C(P p, O o, O n) { O r; do { r = __lwarx(p); } while (r == o && !__stwcx(p, n)); return r; }',
'bool C(P p, O o, O n) { O r; for (;;) { r = __lwarx(p); if (r == o) { if (__stwcx(p, n)) return true; } else return false; } }',
'bool C(P p, O n, O o) { do { if ((O)__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }',
'bool C(P p, O& o, O n) { O r; do { r = __lwarx(p); if (r != o) { return false; } } while (!__stwcx(p, n)); return true; }',
'bool C(P p, O& o, O n) { O r; do { r = __lwarx(p); if (r != o) { o = r; return false; } } while (!__stwcx(p, n)); return true; }',
'O C(P p, O o, O n) { O r; O* q = (O*)p; do { r = __lwarx(q); if (r != o) break; } while (!__stwcx(q, n)); return r; }']
addb=['{ O o; do { o = L(p); } while (X); }','{ O o, n; do { o = L(p); n = o + d; } while (XN); }','{ O o; do { o = L(p); } while (X); return o; }','{ O o; do { o = L(p); } while (X); return o + d; }','{ O o, n; do { o = L(p); n = o + d; } while (XN); return n; }','{ for (;;) { O o = L(p); if (Y) return o; } }','{ for (;;) { O o = L(p); if (Y) break; } }','{ O o = L(p); for (;;) { if (Y) return; o = L(p); } }']
users=['add(&t->n, -1);','volatile O* q = &t->n; add(q, -1);']
for O in types:
 for P in ('volatile O*','O*'):
  for li,l in enumerate(lds):
   if P=='O*' and li==0: continue
   for ci,c in enumerate(cass):
    for ai,a in enumerate(addb):
      k+=1
      val=c.startswith('O '); rev='O n, O o' in c
      def call(n): return ('C%d(p, %s, o)' if rev else 'C%d(p, o, %s)')%(k,n)
      t=lambda n:(call(n)+' != o' if val else '!'+call(n)); y=(call('o + d')+' == o' if val else call('o + d'))
      if 'o = r' in c and ('o; do' not in a and 'O o' not in a): continue
      rt='void' if 'return o' not in a and 'return n' not in a else 'O'
      s='static inline O L%d(P p) %s\nstatic inline %s\nstatic inline %s A%d(P p, int d) %s\n'%(k,l,c.replace(' C(',' C%d('%k),rt,k,a.replace('XN',t('n')).replace('X',t('o + d')).replace('Y',y).replace('L(','L%d('%k))
      s+='void f%d(T* t) { g(t); A%d((P)&t->n, -1); g(t); }\n'%(k,k)
      s=s.replace('P p','%s p'%P).replace('(P)','(%s)'%P); s=re.sub(r'\bO\b',O,s)
      src[k]=s; out.append(s)
open('build/try/at.cpp','w').write(''.join(out))
B='tools/ppu-gcc/'
r=subprocess.run([B+'bin/ppu-lv2-g++','-B'+B+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'bin/ppu-lv2-','-Iinclude','-O2','-S','-o','build/try/at.s','build/try/at.cpp'],capture_output=True,text=True)
print([x for x in r.stderr.split('\n') if 'error' in x][:5])
A=open('build/try/at.s').read(); hit=[]; n=0
for m in re.finditer(r'\n\._Z\d+f(\d+)P1T:(.*?)\n\tblr',A,re.S):
  n+=1
  b=m[2]
  if re.search(r'lwarx 0,0,11',b) and re.search(r'stwcx\. 9,0,11',b): hit.append((b.count('\n'),int(m[1])))
hit.sort(); print(n,len(hit),hit[:10])
for h in hit[:3]: print(src[h[1]])
