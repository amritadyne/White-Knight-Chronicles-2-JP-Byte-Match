from h69 import *
b=open(os.environ['S']+'/ok2/00473158.cpp').read()
core=b[b.index('int lo = 0;'):].replace(', 16)',', sizeof(R))')
T={}
def mk(size,guard,n,l,sw,ty='u32'):
    off=sorted([(n,'int n'),(l,'R* list')]); pos=0; s=''
    for o,x in off: s+=(f' char p{pos:x}[{o-pos}];' if o>pos else '')+f' {x};'; pos=o+4
    rest=f'char c[{size-8}];' if size>16 else 'u32 c, d;'
    c=core.replace('u8 sw','%s sw'%sw)
    return '#include "wkc2.h"\nstruct R { u32 a; u32 key; '+rest+' };\nstruct G {'+s+' };\nextern G* M;\nextern "C" { '+guard[0]+'int fn_ADDR() { '+guard[1]+' '+c+'\n}\n'
import inspect
for sw in ('u8','bool','int'):
  for rt in ('bool','int','u8'):
    for g in ('if (!stub_0045e48c(M)) return 0;','G* m = M; if (!stub_0045e48c(m)) return 0;'):
     for k,mm in enumerate(('u32 c, d;','x')):
      t=mk(92,('static __attribute__((noinline)) '+rt+' stub_0045e48c(G* m) { '+rt+' r; __asm__ volatile ("" : "=r"(r) : "r"(m)); return r; }\n',g),252,244,sw)
      if k: t=t.replace('memcpy(&t, p, sizeof(R)); __builtin_memcpy(p, q, sizeof(R)); __builtin_memcpy(q, &t, sizeof(R));','memcpy(&t, p, sizeof(R)); __builtin_memcpy(p, q, sizeof(R)); __builtin_memcpy(q, &t, sizeof(R));')
      T[f'{sw}{rt}{len(g)}{k}']=t.replace('ADDR','00462968')
sv(0x462968,T,3)
