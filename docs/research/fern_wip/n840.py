"wide _Getffld 0103933c"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run
import mkpad; from n772 import DF
AF='0103933c'; YF='_ZNK11Ng_0103933c7getffldEPcR11Ii_0103933cS2_RK2Lo'
Z=open(S+'/qout_landed/sg_0103d110.cpp').read().replace('0103d110','A'+'_')
Z=Z.replace('A_','@')
HEAD=Z[:Z.index('int Ng_@::getifld')]; HEAD=re.sub(r'static inline __attribute__\(\(always_inline\)\) void pad_.*\n','',HEAD)
HEAD=HEAD.replace('u32 fl, const Lo& lo) const;','const Lo& lo) const;').replace('getifld','getffld').replace('extern "C" const void* mchr','struct Lcv { char* dp; };\nextern "C" Lcv* lcv_@() throw() __asm__("fn_00b90cf0");\nextern "C" const void* mchr')
HEAD=HEAD.replace('  void inc() {','  void incx() __asm__("fn_0102b48c");\n  void inc() {')
def eqm(c): return "({ E a_, b_; a_ = *f; b_ = mk('%s', cv); a_ == b_; })"%c
O=dict(DG="e0 <= *f && *f <= e0 + 9",ND="!(e0 <= *f && *f <= e0 + 9)",PUT="*p++ = (char)((*f - e0) + '0'), ++sg;",EZ='*f == e0',GS="Bs<char> gs((u32)1, '\\0');",DEC="  int pt = 0; int sg = 0; bool sd = false; bool bad = false;\n",
NG="*q == 127 || *q <= '\\0'",KS="g.size() == 0 ? (E)0 : pf.ts()",APP="gs.appendi((u32)1, '\\0'); ++gi;")
BODY='''int Ng_@::getffld(char* a, Ii_@& f, Ii_@& l, const Lo& lo) const {
  const Pf_@& pf = uf_@(lo);
  const Bs<char> g = pf.gr();
  const E e0 = mk('0', cv);
  PAD
  char* p = a;
  if (f.eqx(l)) ;
  else if (PL) *p++ = '+', f.incx();
  else if (MI) *p++ = '-', f.incx();
DEC  const char* q = g.cstr();
  if (NG) {
    for (; !f.eqx(l) && DG; sd = true, f.incx())
      if (36 <= sg) ++pt;
      else if (EZ && sg == 0) ;
      else { PUT }
  } else {
    const E ks = KS;
    GS
    u32 gi = 0;
    for (; !f.eqx(l); f.incx())
      if (DG) {
        sd = true;
        if (36 <= sg) ++pt;
        else if (EZ && sg == 0) ;
        else { PUT }
        if (gs.at(gi) != 127) ++gs.at(gi);
      } else if (gs.at(gi) == '\\0' || ks == (E)0 || *f != ks) break;
      else { APP }
    if (gi == 0) ;
    else if ('\\0' < gs.at(gi)) ++gi;
    else bad = true;
    while (!bad && 0 < gi)
      if (*q == 127) break;
      else if ((0 < --gi && *q != gs.at(gi)) || (0 == gi && *q < gs.at(gi))) bad = true;
      else if ('\\0' < q[1]) ++q;
  }
  if (sd && sg == 0) *p++ = '0';
  if (!f.eqx(l) && *f == pf.dp()) { *p++ = lcv_@()->dp[0]; f.incx(); }
  if (sg == 0) {
    for (; !f.eqx(l) && EZ; sd = true, f.incx()) --pt;
    if (pt < 0) *p++ = '0', ++pt;
  }
  for (; !f.eqx(l) && DG; sd = true, f.incx())
    if (sg < 36) { PUT }
  if (sd && !f.eqx(l) && (Le || LE)) {
    *p++ = 'e', f.incx();
    sd = false;
    if (f.eqx(l)) ;
    else if (PL) *p++ = '+', f.incx();
    else if (MI) *p++ = '-', f.incx();
    for (; !f.eqx(l) && EZ; ) sd = true, f.incx();
    if (sd) *p++ = '0';
    sg = 0;
    for (; !f.eqx(l) && DG; sd = true, f.incx())
      if (sg < 8) { PUT }
  }
  if (bad || !sd) p = a;
  *p = '\\0';
  return pt;
}
'''
def mk6(o={},opt=None,n=0,f=lambda t:t,h=lambda t:t):
  b=BODY; d=dict(O,PL=eqm('+'),MI=eqm('-'),Le=eqm('e'),LE=eqm('E')); d.update(o)
  for k in ('PL','MI','Le','LE','NG','KS','GS','APP','PUT','EZ','DG','DEC'): b=re.sub(r'\b%s\b'%k,lambda m:d[k],b) if k!='DEC' else b.replace('DEC',d[k])
  pd=''
  if n: pd=DF+'static inline __attribute__((always_inline)) void pad_(u32 x) { '+mkpad.stm(n)+' }\n'; b=b.replace('  PAD\n','  pad_((u32)a);\n')
  else: b=b.replace('  PAD\n','')
  H=HEAD
  if opt is not None: H=re.sub(r'(#define XS_\w+( \d)?\n)+',opt,H,1)
  return h(H).replace('@',AF)+pd+f(b).replace('@',AF)+'// as .%s %s\n'%(YF,AF)
P0='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n'
if __name__=='__main__':
  J=[(mk6({},P0+o,n),k+str(n)) for k,o in (('a','#define XS_FILLG 3\n#define XS_DTJ\n#define XS_TDW 1\n#define XS_TIDY_CALL\n'),('b','#define XS_FILLG 1\n#define XS_TIDY_CALL\n'),('c','#define XS_FILLG 1\n#define XS_DTJ\n#define XS_TIDY_CALL\n')) for n in (0,150,300)]
  r=run(AF,YF,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AF,'w').write(J[r[0][2]][0])
