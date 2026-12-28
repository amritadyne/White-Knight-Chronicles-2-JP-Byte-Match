import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n671 import *; import n672
from n672 import body,C,L,E_,X
A='__attribute__((always_inline))'
def fin(a,t,n):
  if n: t=pad(t,n).replace('#define P1_','/* dead code: only its size counts, against the limit on inlining into one function */\n#define P1_',1)
  t=t.replace('; if (f.eq(l))',';\n  if (f.eq(l))').replace('; if (s.size()',';\n  if (s.size()').replace(' return f;','\n  return f;')
  open('build/try/sg_%s.cpp'%a,'w').write(t); open(S+'/qsyms.new','a').write('%s src/game/sg_%s.cpp:.%s\n'%(a,a,re.search(r'// as \.(\S+)',t).group(1)))
open(S+'/qsyms.new','w').close()
B='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n'
if __name__=="__main__": fin('01053d58',mk('01053d58','char','01051358','Bs<E>&',BB['0'],o=B+'#define XS_TIDY_CALL\n')[0],0)
if __name__=="__main__": fin('01037248',mk('01037248','u16','01034b60','Bs<E>&',BB['0'],o='#define XS_AI %s\n#define XS_AIG %s\n'%(A,A)+B+'#define XS_DTD\n#define XS_TIDY_CALL\n')[0],758)
if __name__=="__main__": fin('01054074',mk('01054074','char','01051358','double&',body(C['0'],L['0'],E_['1']).replace('fn_@F','fn_00ba5830'),o=B+'#define XS_DTJ\n#define XS_TIDY_CALL\n',X=X.replace('00bc0b2c','00ba5830'))[0],705)
