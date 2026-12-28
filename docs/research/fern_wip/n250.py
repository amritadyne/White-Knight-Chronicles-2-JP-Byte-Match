import os,re,sys; S=os.environ['S']; from kp import *
import bat
s=open(S+'/t86.cpp').read(); L=s.rstrip().split('\n'); hd='\n'.join(L[:-1])+'\n'; fn=L[-1]; A='00bb8614'
IF='if (cq_00bb8614(i.name(), "*") == 0) throw re_00bb8614("bad locale name");'; assert IF in fn,fn
V=[fn]
V.append('static inline void ck(const Lf_00bb8614& i) { %s }\n'%IF+fn.replace(IF,'ck(i);'))
V.append('static inline void ck(const Lf_00bb8614& i) { %s }\n'%IF.replace('i.name()','i.n')+fn.replace(IF,'ck(i);'))
V.append('static inline Ss nn(const Lf_00bb8614& i) { return i.n; }\n'+fn.replace('i.name()','nn(i)'))
V.append(fn.replace(IF,'if (!(cq_00bb8614(i.name(), "*") != 0)) throw re_00bb8614("bad locale name");'))
V.append(fn.replace(IF,'bool b = cq_00bb8614(i.name(), "*") == 0; if (b) throw re_00bb8614("bad locale name");'))
V.append(fn.replace(IF,IF.replace('throw re_00bb8614("bad locale name");','{ const char* m = "bad locale name"; throw re_00bb8614(m); }')))
V.append(fn.replace(IF,IF.replace('throw re_00bb8614("bad locale name");','{ re_00bb8614 e("bad locale name"); throw e; }')))
V.append(fn.replace(IF,IF.replace('re_00bb8614("bad','re_00bb8614((const Ss&)Ss("bad').replace('name")','name"))')))
H2=[hd]
r=re.search(r'explicit re_00bb8614\(const Ss& m\)[^}]*\}',hd).group(0); print(r)
for x in ('explicit re_00bb8614(const Ss& m) : s(m) {}','explicit re_00bb8614(const Ss& m) : ex_00bb8614("") , s(m) {}','explicit re_00bb8614(const Ss& m) : s(m, Ss::Asn()) { }  re_00bb8614(const re_00bb8614& o) : ex_00bb8614(o), s(o.s) {}'):
  h=hd.replace(r,x)
  if '("")' in x: h=h.replace('ex_00bb8614() throw() {}','ex_00bb8614() throw() {} ex_00bb8614(const char*) throw() {}')
  H2.append(h)
# exceptions: base inline destructor
H2.append(re.sub(r'virtual ~ex_00bb8614\(\) throw\(\);','virtual ~ex_00bb8614() throw() __asm__("fn_00badb1c");',hd))
H2.append(re.sub(r'virtual ~ex_00bb8614\(\) throw\(\);','virtual ~ex_00bb8614();',hd))
J=[(h+f+'\n',(a,b)) for a,h in enumerate(H2) for b,f in enumerate(V)]
R=run(A,'_ZN11Lc_00bb8614C1EPKci',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R])
