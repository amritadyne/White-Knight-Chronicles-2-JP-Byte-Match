# wide _Putmfld 01037b64 from the narrow one
import os,sys,re,difflib; S=os.environ['S']; sys.path.insert(0,S); import bat; from dual_c import comp
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
A='01037b64'; TG=bat.target(A)
t=open(S+'/pm_ok.cpp').read().replace('0104f854',A)
def r(a,b,n=None):
  global t
  assert a in t,a; t=t.replace(a,b) if n is None else t.replace(a,b,n)
r('typedef char E;','typedef u16 E;\nDTC'); r('return (unsigned char)c; }','return c; }')
r('struct Lo { Lm* p;','struct Lo { Fb* p;'); r('~Lo() throw() { if (p != 0) delete p->dec(); }','~Lo() throw() __asm__("fn_0102b6a4");'); r('struct Lm : Fb { char pad[64]; };\n','')
r(' { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; }',' { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_%s& asc(E c) __asm__("fn_0102b2fc");'%A)
r('fn_00bce330','fn_0102d400'); r('fn_0104a720','fn_01031c64'); r('fn_0104f618','fn_0103491c')
r('struct Mw_%s {'%A,'struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };\nextern "C" int m2w_%s(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");\nstatic inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_%s(&w, &c, 1, &s, cv); return w; }\nstruct Mw_%s {'%(A,A,A))
r('  Oi_%s putm('%A,'  static Oi_%s puc(Oi_%s d, It p, u32 n) { for (; 0 < n; --n, ++d, ++p) (*d).asc(*p); return d; }\n  Oi_%s putm('%(A,A,A))
r("const E e0 = '0';","const E e0 = mk('0', cv);")
r('as1(sg, p->ns())','sg.assigni(p->ns(), 0, (u32)-1)')
r('sy = p->cs();','as1(sy, p->cs());')
r('d = put(d, beg(sy), sy.size())','d = puc(d, beg(sy), sy.size())')
r('if (fd == 0) d = put(','if (fd == 0) d = puc(')
r('else { d = put(d, beg(v), v.size() - fd)','else { d = puc(d, beg(v), v.size() - fd)'); r('d = put(d, ene(v) - fd, fd)','d = puc(d, ene(v) - fd, fd)')
r('XS_MY2 2','XS_MY2 2\n#define XS_AI __attribute__((always_inline))')
r('cb7stub_BsIcE','tb7stub_BsItE')
r('if (i) p = &uf1_%s(io.getloc()); else p = &uf0_%s(io.getloc());'%(A,A),'if (i) p = &uf0_%s(io.getloc()); else p = &uf1_%s(io.getloc());'%(A,A)); r('Mp_%s(r, false)'%A,'Mp_%s(r, true)'%A)
BASE=t; Y=re.findall(r'// as \.(\S+)',t)[-1]
D1='template <> inline Bs<char>::~Bs() { tidy(true, 0); }\n'
def rp(*p):
  def f(t):
    for a,b in p: assert a in t,a; t=t.replace(a,b)
    return t
  return f
def ap(*fs):
  def f(t):
    for x in fs: t=x(t)
    return t
  return f
def g(*fs,dtc=D1): return ap(*fs)(BASE).replace('DTC',dtc)
def dl(O): return sum(1 for l in difflib.unified_diff(TG,O,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---'))
def ev(J,top=20,out='w_wd',sh=True):
  def one(j):
    try: O=comp(Y,j[0],['-O2'])
    except Exception as e: return (9999,j[1])
    return (dl(O),j[1]) if O else (9999,j[1])
  with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
  o=sorted(range(len(J)),key=lambda k:R[k][0]); open(S+'/%s.cpp'%out,'w').write(J[o[0]][0])
  d=defaultdict(list)
  for x in R: d[x[0]].append(x[1])
  for k in sorted(d)[:top]: print(k,len(d[k]),d[k][:6])
  return R
def show(s,n=1):
  O=comp(Y,s,['-O2'])
  for l in list(difflib.unified_diff(TG,O,lineterm='',n=n))[2:]: print(l)
if __name__=='__main__': ev([(g(),'0'),(g(dtc=''),'nd')])
