import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n774; from n774 import *
def cm(k):
  X={'a':r"({ E a_, b_; a_ = *f; b_ = \1; a_ == b_; })",'b':r"({ E a_ = *f; E b_ = \1; a_ == b_; })",'c':r"({ const E& a_ = *f; const E& b_ = \1; a_ == b_; })",'d':r"(a_ = *f, b_ = \1, a_ == b_)",'e':r"({ int a_ = *f; a_ == \1; })",'f':r"({ E a_ = *f; const E& b_ = \1; a_ == b_; })"}
  def f(t):
    t=re.sub(r"\*f == (mk\('.', cv\))",X[k],t)
    return t.replace('  char* p = a;','  E a_, b_;\n  char* p = a;') if k=='d' else t
  return f
E0={'0':lambda t:t,'1':lambda t:t.replace('*f == e0','e0 == *f'),'2':lambda t:t.replace('*f == e0','({ E a_ = *f; a_ == e0; })')}
PP={'0':lambda t:t,'1':lambda t:t.replace('  char* p = a;\n','').replace('  const Bs<char> g =','  char* p = a;\n  const Bs<char> g ='),'2':lambda t:t.replace('  char* p = a;\n','').replace('  const Pf_0103d110& pf','  char* p = a;\n  const Pf_0103d110& pf'),'3':lambda t:t.replace('  char* p = a;\n','').replace('  const E ks','  char* p = a;\n  const E ks')}
def ch(k,e,p,o='J',n=0): return PP[p](E0[e](cm(k)(go(0,o,n))))
if __name__=='__main__':
  J=[(ch(k,e,p),k+e+p) for k in 'abcdef' for e in E0 for p in PP]
  J+=[(ch('d','0','0',o,n),o+str(n)) for o in 'JK' for n in range(300,620,12)]
  r=shape(A,SY,J,['-O2']); print([x[:2] for x in r][:24]); r=run(A,SY,J,['-O2']); print([x[:2] for x in r][:24]);open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
