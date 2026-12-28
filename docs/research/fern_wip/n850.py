"narrow _Getffld 01043160"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n842; from n842 import *
import n820
AN='01043160'; YN=YF.replace('0103933c',AN)
IN=n820.QIT.replace('_A','_@')
print(IN[-1500:]) if len(sys.argv)>1 and sys.argv[1]=='p' else 0
H=HEAD.replace('typedef u16 E;','typedef char E;').replace('fn_01039114','fn_00bce350')
i=H.index('struct Sb_@'); j=H.index('static inline bool eqe('); H=H[:i]+IN+H[j:]
H=re.sub(r'  E peekx\(\) const.*\n','',H)
H=re.sub(r'(static inline bool eqe\(.*\n)\s*\1',r'\1',H)
H=H.replace('  E peek() const','  E peekx() const __asm__("fn_01042cb4");\n  E peek() const',1)
if 'bool eqx(' not in H: H=H.replace('  bool eq(','  bool eqx(const Ii_@& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }\n  bool eq(',1)
def eqc(c): return "*f == '%s'"%c
OPN=dict(O2,DEC=D5,PL=eqc('+'),MI=eqc('-'),Le=eqc('e'),LE=eqc('E'),EZ="*f == '0'",DG="'0' <= *f && *f <= '9'",PUT="*p++ = (char)((*f - '0') + '0'), ++sg;")
def nar(x,opt='#define XS_FILLG 1\n#define XS_DTJ\n#define XS_TIDY_CALL\n',n=0,o={},f=lambda t:t,h=lambda t:t):
  def g(b):
    b=q1(b); b=b.replace("  const E e0 = mk('0', cv);\n",'').replace('f.incx()','++f')
    p=b.split('f.eqx(l)'); r=p[0]
    for k in range(1,len(p)): r+=('f.eqx(l)' if k-1 in x else 'f.eq(l)')+p[k]
    return f(r)
  import n840; sv=n840.HEAD; n840.HEAD=H; d=dict(OPN); d.update(o)
  t=mk6(d,P0+opt,n,g,lambda t:h(hl(t))); n840.HEAD=sv
  return t.replace(AF,AN)
if __name__=='__main__':
  J=[(nar(x,o),k+str(x)) for k,o in (('J','#define XS_FILLG 1\n#define XS_DTJ\n#define XS_TIDY_CALL\n'),('T','#define XS_FILLG 1\n#define XS_TIDY_CALL\n'),('n','#define XS_FILLG 1\n')) for x in ((3,4,5,6,7),(3,4,5,6,8),(0,),(5,6,7,8,9))]
  r=run(AN,YN,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AN,'w').write(J[r[0][2]][0])
