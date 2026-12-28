import os,sys; S=os.environ['S']; sys.argv=['x','none']; exec(open(S+'/n216.py').read())
BIG=1
THS=(0,1);AIS=(0,1);TDS=(0,1)
def go5(a,sy,bodies):
  J=[]
  for th in THS:
   for ai in AIS:
    for td in TDS:
     for k,b in enumerate(bodies):
      h=loc.base(th,ai,'grow').replace('@D',D).replace('static void add(Li_X* t, Fc_X* f, sz id);','static void add(Li_X* t, Fc_X* f, sz id) __asm__("fn_00bb6d64");').replace('virtual ~Fc_X() {}','@V').replace('char* fn_00bbece4(int, const char*);','char* fn_00bbece4(int, const char*) throw();')
      if td: h='#define GS_TIDY_DTOR\n'+h
      J.append(((h.replace('@V','virtual ~Fc_X() {}')+b+'\n').replace('_X','_'+a),(th,ai,td,k)))
  sy=sy.replace("X",a); LASTJ=J; [open(S+"/lj_%d.cpp"%q,"w").write(x[0]) for q,x in enumerate(J[:80])]; R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print(a,[(r[0],J[r[2]][1]) for r in R][:60])
B='struct Lv_X { u32 z[21]; }; extern "C" Lv_X* fn_00bbe51c();\nstruct Lf_X { Lk_X l; Lv_X v; Ss o, n; Lf_X(const char* q); };\nLf_X::Lf_X(const char* q) : l(0), v(*fn_00bbe51c()) { o.asni(fn_00bbece4(63, 0)); @S }'
for a,m in (('00bb2c14','asng'),('00bb247c','asni')):
  V=[B.replace('@S',s.replace('ASN',m)) for s in ('const char* r = 0; if (q != 0) r = fn_00bbece4(63, q); n.ASN(r != 0 ? r : "*");','n.ASN(q == 0 || (q = fn_00bbece4(63, q)) == 0 ? "*" : q);','if (q != 0) q = fn_00bbece4(63, q); n.ASN(q != 0 ? q : "*");','if (q != 0) q = fn_00bbece4(63, q); if (q == 0) q = "*"; n.ASN(q);')]
  go5(a,'_ZN11Lf_XC1EPKc',V)
