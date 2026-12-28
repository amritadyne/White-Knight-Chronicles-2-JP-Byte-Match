import sys,re,os;sys.argv=['x','1','1']
import bat; from vall import *
src=open('src/game/CLogicStoneManager_CMyMQEx_3_xran.cpp').read()
X=src[src.index('namespace std {'):src.index('extern "C" void fn_00c3108c')].replace('out_of_range','length_error')
def asm(x): 
    x=x.replace('string(const char* s);','string(const char* s) __asm__("fn_00c226e0");').replace('unsigned int _Newsize = 0) throw();','unsigned int _Newsize = 0) throw() __asm__("fn_00c2eef4");')
    return x.replace('string& assign(const string& r, unsigned int pos, unsigned int n);','string& assign(const string& r, unsigned int pos, unsigned int n) __asm__("fn_00bd78d8");')
def conv(s,ext=False):
    x=asm(X)
    if ext: x=x.replace('string(const string& r) { _Tidy(); assign(r, 0, (unsigned int)-1); }','string(const string& r) __asm__("fn_00c2fbd0");')
    i=s.index('namespace std {'); j=s.index('\n}\n',i)+3
    s=s[:i]+x+s[j:]
    return s
if __name__=='__main__':
  for a,k in (('00c31f48','arr'),('00c32b8c','s'),('00c32b8c','arr'),('00c2fec0','arr'),('00c30a08','arr')):
    s=conv(open(S+'/va_%s_%s.cpp'%(a,k)).read(),FN[a][1]); T=bat.target(a); r=compf('8insert_nE',1,s,['-O2']); print(a,k,(bat.sc(T,r[1]),len(T),len(r[1])) if r!='x' else ERR[-1][-300:]); open(S+'/vb_%s_%s.cpp'%(a,k),'w').write(s)
