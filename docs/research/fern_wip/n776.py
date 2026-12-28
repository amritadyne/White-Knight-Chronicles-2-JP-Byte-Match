import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n775; from n775 import *
R=lambda a,b: (lambda t: t.replace(a,b))
def H(*p):
  def f(t):
    for a,b in p: assert a in t,a; t=t.replace(a,b)
    return t
  return f
U='const Pf_0103d110& pf = uf_0103d110(lo);'
Q={'0':lambda t:t,'1':H((U,'const Pf_0103d110* pp = &uf_0103d110(lo); const Pf_0103d110& pf = *pp;')),'2':H(('extern const Pf_0103d110& uf_','extern const Pf_0103d110* uf_'),(U,U.replace('uf_','*uf_'))),
'3':H(('extern const Pf_0103d110& uf_','extern const Pf_0103d110* uf_'),(U,U.replace('& pf','* pf')),('pf.','pf->')),
'4':H(('  char* p = a;\n',''),('f.eq(l)) ;','f.eq(l)) p = a;'),('*p++ = \'+\'','p = a, *p++ = \'+\'')) if 0 else H(('const E ks','E ks'),('const E e0','E e0')),
'5':H(('fl &= 0xe00;\n','fl &= 0xe00;\n')),
'6':H(('const E e0 = mk(\'0\', cv);\n','const E e0 = mk(\'0\', cv);\n'),('char* a,','char* const a,')),
'7':H(('const Bs<char> g = pf.gr();','const Bs<char> g(pf.gr());')),
'8':H(('bool sd = false;','bool sd; sd = false;')),
'9':H(('char* p = a;','char* p; p = a;')),
'A':H(('char* p = a;','char* p = &a[0];'),('fl &= 0xe00;','const u32 fl2 = fl & 0xe00;'),('fl ==','fl2 ==')),
'B':H((U,'const Lo& l2 = lo; const Pf_0103d110& pf = uf_0103d110(l2);')),
}
if __name__=='__main__':
  J=[(Q[k](ch('a','1','0',o,n)),k+o+str(n)) for k in Q for o,n in (('J',0),('D',0),('d',0),('K',340))]
  J+=[(ch('a','1','0',o,n),'-'+o+str(n)) for o in 'D' for n in range(0,420,20)]
  J+=[(ch('a','1','0',o,n),'-'+o+str(n)) for o in 'JK' for n in range(360,460,8)]
  r=run(A,SY,J,['-O2']); print([x[:2] for x in r][:24]);open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
