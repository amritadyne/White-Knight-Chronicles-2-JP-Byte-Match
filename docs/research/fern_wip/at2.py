import itertools,subprocess,re,sys
H='#include "wkc2.h"\n#include <ppu_intrinsics.h>\nextern "C" { bool ok(void*); void g(void*); }\nstruct T { u32 z[114]; u32 n; bool b; };\n#define LK(x) __builtin_expect(!!(x),1)\n#define UL(x) __builtin_expect(!!(x),0)\n'
W='__lwarx(p)'; 
bodies=[]
L0='o = *p; __isync();'
for O in ('u32','int','s64','u64'):
 for ne in ('r != o','(r ^ o) != 0','r - o','!(r == o)','(u32)r != (u32)o','UL(r != o)','LK(r != o)'):
  for st in ('!__stwcx(p, n)','__stwcx(p, n) == 0','__stwcx(p, n) != 1','(__stwcx(p, n) ^ 1)','UL(!__stwcx(p, n))','LK(!__stwcx(p, n))'):
   for n0 in ('o - 1','o + (O)-1'):
    F=[ 'O o, r, n; do { %s n = %s; do { r = %s; if (%s) break; } while (%s); } while (r != o);'%(L0,n0,W,ne,st),
        'O o, r, n; top: %s n = %s; in: r = %s; if (%s) goto top; if (%s) goto in;'%(L0,n0,W,ne,st),
        'O o, r, n; bool k; do { %s n = %s; k = false; do { r = %s; if (%s) goto c; } while (%s); k = true; c: ; } while (!k);'%(L0,n0,W,ne,st),
        'O o, r, n; for (;;) { %s n = %s; for (;;) { r = %s; if (%s) break; if (!(%s)) goto d; } } d: ;'%(L0,n0,W,ne,st),
        'O o, r, n; bool k; do { %s n = %s; r = %s; k = !(%s); while (k && (%s)) { r = %s; k = !(%s); } } while (!k);'%(L0,n0,W,ne,st,W,ne),
        'O o, r, n; bool a; do { %s n = %s; do { r = %s; a = (%s); if (a) break; } while (%s); } while (a);'%(L0,n0,W,ne,st),
    ]
    for f in F: bodies.append(re.sub(r'\bO\b',O,f))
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
