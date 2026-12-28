"wide _Fput 01040308"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run
import mkpad; from n772 import DF
AP='01040308'; YP='_ZNK11Np_010403084fputE11Oi_01040308R3IostPcjjjj'
Z=open(S+'/qout_landed/sg_0103c018.cpp').read().replace('0103c018','@')
HP=Z[:Z.index('Oi_@ Np_@::iput')].replace('Oi_@ iput(Oi_@ d, Ios& io, E c, char* b, u32 n) const;','Oi_@ fput(Oi_@ d, Ios& io, E c, char* p, u32 be, u32 af, u32 tr, u32 n) const;')
HP=HP.replace('struct Mb {','struct Lcv { char p[44]; char* dp; };\nextern "C" Lcv* lcv_@() throw() __asm__("fn_00b90cf0");\nextern "C" u32 cspn_@(const char* s, const char* t) throw() __asm__("fn_00b938e8");\nstruct Mb {',1)
BP='''Oi_@ Np_@::fput(Oi_@ d, Ios& io, E c, char* p, u32 be, u32 af, u32 tr, u32 n) const {
  const Pf_@& pf = uf_@(io.getloc());
  Bs<char> g = pf.gr();
  const E ks = pf.ts();
  Bs<char> gs;
  const E e0 = mk('0', cv);
  bool sg = *p == '+' || *p == '-';
  char pt[3];
  pt[0] = lcv_@()->dp[0]; pt[1] = 'e'; pt[2] = '\\0';
  if (*g.cstr() != 127 && '\\0' < *g.cstr()) {
    gs.appends(p, n);
    const char* e;
    if ((e = mchr_@(p, 'e', n)) == 0) gs.appendi(tr, '0'); else gs.insert(e - p, tr, '0');
    if ((e = mchr_@(p, pt[0], n)) == 0) gs.appendi(be, '0');
    else { gs.insert(e - p + 1, af, '0'); gs.insert(e - p, be, '0'); }
    const char* q = g.cstr();
    u32 o = cspn_@(gs.cstr(), pt);
    while (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {
      gs.insert(o -= *q, 1, ',');
      if ('\\0' < q[1]) ++q;
    }
    p = (char*)gs.cstr();
    be = 0; af = 0; tr = 0;
    n = gs.size();
  }
  u32 z;
  z = be + af + tr + n;
  z = io.width() <= 0 || (u32)io.width() <= z ? 0 : (u32)io.width() - z;
  u32 a = io.flags() & 0x1c0;
  if (a != 0x40 && a != 0x100) { d = rep(d, c, z); z = 0; }
  else if (a == 0x100) { if (sg) { d = putc(d, p, 1); ++p; --n; } d = rep(d, c, z); z = 0; }
  const char* r = mchr_@(p, pt[0], n);
  if (r != 0) {
    u32 k = r - p + 1;
    d = putg(d, p, k - 1, ks);
    d = rep(d, e0, be);
    d = rep(d, pf.dp(), 1);
    d = rep(d, e0, af);
    p += k; n -= k;
  }
  if ((r = mchr_@(p, 'e', n)) != 0) {
    u32 k = r - p + 1;
    d = putg(d, p, k - 1, ks);
    d = rep(d, e0, tr); tr = 0;
    d = putc(d, io.flags() & 4 ? "E" : "e", 1);
    p += k; n -= k;
  }
  d = putg(d, p, n, ks);
  d = rep(d, e0, tr);
  io.width(0);
  return rep(d, c, z);
}
'''
P0='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_INS\n'
def fp(opt,n=0,f=lambda t:t,h=lambda t:t):
  H=re.sub(r'(#define XS_\w+( \d)?\n)+',lambda m:P0+opt,HP,count=1); b=f(BP); pd=''
  if n: pd=DF+'static inline __attribute__((always_inline)) void pad_(u32 x) { '+mkpad.stm(n)+' }\n'; b=b.replace("cv);\n","cv);\n  pad_((u32)p);\n",1); assert 'pad_(' in b
  return (h(H)+pd+b+'// as .%s %s\n'%(YP,AP)).replace('@',AP)
if __name__=='__main__':
  J=[(fp(o,n),k+str(n)) for k,o in (('T','#define XS_FILLG 1\n#define XS_TIDY_CALL\n'),('J','#define XS_FILLG 1\n#define XS_DTJ\n#define XS_TIDY_CALL\n'),('W','#define XS_FILLG 3\n#define XS_DTJ\n#define XS_TDW 1\n#define XS_TIDY_CALL\n')) for n in (0,150,300)]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
