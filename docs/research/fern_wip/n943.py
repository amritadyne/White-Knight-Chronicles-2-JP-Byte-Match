import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n940 import *
b=open(S+'/near_wd.cpp').read(); i=b.index('putm(',b.rindex('const {')-200); i=b.index('{\n',b.rindex('::putm('))
top=b.index('typedef u16 E;')
J=[(b,'0')]
DD='static inline __attribute__((always_inline)) void dn_(u32 x) { x = x * 3 + (x >> 1); }\n'
FORMS=['dn_(fd); ','{ const u32& a_ = fd; u32 k_ = a_ + 1; k_++; } ']
for f in FORMS:
  for m in re.finditer(r'(?:[;{}] |: )(?=[a-zA-Z*+({])',b[i:]):
    q=i+m.end()
    if b[q:q+4]=='else' : continue
    J.append((b[:top]+DD+b[top:q]+f+b[q:],'%s|%s'%(f[:5],b[q-20:q+18].replace('\n',' '))))
if __name__=='__main__': print(len(J)); ev(J,out='w_43')
