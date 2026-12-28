import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n703 import *
def w(a,t,sy): open('build/try/sg_%s.cpp'%a,'w').write(t); open(S+'/qsyms.new','a').write('%s src/game/sg_%s.cpp:.%s\n'%(a,a,sy))
G=[t for t,n in Q if n=='m200'][0]
def wide(q,lt,z='E'):
  "wide version of the narrow text"
  A='0102dda8'; t=G.replace('0104beb8',A).replace('typedef char E;','typedef u16 E;').replace('return (unsigned char)c;','return c;').replace('return (char)c;','return (E)c;')
  t=t.replace('static inline char tc','static inline E tc').replace('return (char)c;','return (E)c;')
  t=t.replace('  E peek() const','  E peekx() const __asm__("fn_0102b3c0");\n  E peek() const',1).replace('if (!got) peek(); if (!r.got) r.peek();','if (!got) peekx(); if (!r.got) r.peekx();')
  t=t.replace('struct Tg_','''struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_%s(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_%s(&w, &c, 1, &s, cv); return w; }
struct Tg_'''%(A,A),1)
  i=t.index('  char ac[32]'); j=t.index('  if (!sd) p = ac;')
  b='''  @1
  if (f.ne(l)) { if (*f == mk('+', cv)) { *p++ = '+'; ++f; } else if (*f == mk('-', cv)) { *p++ = '-'; ++f; } }
  @2bool sd = false;
  for (; f.ne(l) && *f == Z; ++f) sd = true;
  if (sd) *p++ = '0';
  for (char* const pe = &ac[31]; f.ne(l) && @L; ++f, sd = true) { *p = (char)(@V); if (p < pe) ++p; }
'''
  Z=z+" Z = mk('0', cv);"
  b=b.replace('@1','char ac[32]; char* ep; int er; char* p = ac; '+(Z if q=='0' else '')).replace('@2',Z+' ' if q=='1' else '').replace('@L',lt[0]).replace('@V',lt[1])
  return t[:i]+b+t[j:]
if __name__=='__main__':
  open(S+'/qsyms.new','w').close(); w(a,G,sy)
  A='0102dda8'; sw=sy.replace(a,A); J=[]
  for q in '01':
   for x,l in {'0':'Z <= *f && *f <= Z + 9','1':'*f >= Z && *f <= Z + 9','2':'Z <= *f && Z + 9 >= *f','3':'!(*f < Z) && !(Z + 9 < *f)'}.items():
    for y,v in {'0':"*f - Z + '0'",'1':"'0' + (*f - Z)"}.items():
     for z in ('E','const E&'): J.append((wide(q,(l,v),z),q+x+y+z[-1]))
  r=shape(A,sw,J,['-O2']); print([x[:2] for x in r][:20],str(r[-1])[:200]); open(S+'/gi_%s.cpp'%A,'w').write(J[r[0][2]][0]);open(S+'/gi_%s.sy'%A,'w').write(sw); print(run(A,sw,J,['-O2'])[:2])
