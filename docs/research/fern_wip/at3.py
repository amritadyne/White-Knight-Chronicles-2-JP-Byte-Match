import itertools,subprocess,re,sys
H='#include "wkc2.h"\n#include <ppu_intrinsics.h>\nextern "C" { bool ok(void*); void g(void*); }\nstruct T { u32 z[114]; u32 n; bool b; };\n#define LK(x) __builtin_expect(!!(x),1)\n#define UL(x) __builtin_expect(!!(x),0)\n'
W='__lwarx(p)'; 
bodies=[]
CS=['u32 cs(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }','bool cs(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) return false; } while (!__stwcx(p, n)); return true; }','u32 cs(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return r; } while (!__stwcx(p, n)); return o; }','bool cs(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }','u32 cs(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); } while (r == o && !__stwcx(p, n)); return r; }']
pre=''
for i,c in enumerate(CS):
  pre+='static inline '+c.replace(' cs(',' cs%d('%i)+'\n'
  v=c.startswith('u32'); 
  for n in ('o - 1','n'):
    t='cs%d(p, o, %s)'%(i,n)+(' != o' if v else ''); t=t if v else '!'+t
    for w in ('UL(%s)','%s','LK(%s)'):
      ld='o = *p; __isync();'+(' n = o - 1;' if n=='n' else '')
      bodies+=['u32 o, n; do { %s } while (%s);'%(ld,w%t),'u32 o, n; for (;;) { %s if (%s) continue; break; }'%(ld,w%t),'u32 o, n; for (;;) { %s if (!(%s)) break; }'%(ld,w%t)]
H+=pre
out=[H]+['void f%d(T* t) { g(t); volatile u32* p = &t->n; %s g(t); }\n'%(i,b) for i,b in enumerate(bodies)]
open('build/try/at.cpp','w').write(''.join(out))
B='tools/ppu-gcc/'
r=subprocess.run([B+'bin/ppu-lv2-g++','-B'+B+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'bin/ppu-lv2-','-Iinclude','-O2','-S','-o','build/try/at.s','build/try/at.cpp'],capture_output=True,text=True)
print([x for x in r.stderr.split('\n') if 'error' in x][:5])
A=open('build/try/at.s').read(); hit={}; n=0
for m in re.finditer(r'\n\._Z\d+f(\d+)P1T:(.*?)\n\tblr',A,re.S):
  n+=1; b=m[2]
  if re.search(r'lwarx 0,0,11',b) and re.search(r'stwcx\. 9,0,11',b):
    q=re.sub(r'\.L\d+','L',b[b.index('bl .g'):]); hit.setdefault(q,[]).append(int(m[1]))
print(n,len(hit))
for q,l in sorted(hit.items(),key=lambda x:len(x[0]))[:7]: print(len(l),bodies[l[0]]); print('   ',re.sub(r'\s+',' ',q.replace('#APP','').replace('#NO_APP','').replace('\n',';'))[:420])
