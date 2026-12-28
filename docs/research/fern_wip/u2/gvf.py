import sys,os;sys.argv=['x','1','1']
import bat,re; from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S']; h=open(S+'/inc/wkc2_gvector.h').read()
FL=[('00c3175c','char a[32]; u32 b;',0),('00c32b8c','u8 a[2]; u16 b;',0),('00c30a08','u16 a[2];',1),('00c2fec0','u16 a[2];',1),('00c303bc','u16 a[2];',1),('00c31f48','u16 a[2];',0)]
def txt(a,el,cc,k):
    n='elem_'+a
    return '// flags: -O2\n'+('#define GV_COPY_CALL\n' if cc else '')+'#include "wkc2_gvector.h"\n\n// std::vector<%s>::_Insert_n: insert n copies of a value.\n'%n+''.join('struct user%d_%s;\n'%(i,a) for i in range(k))+'struct %s { %s };\ntemplate void Vec<%s>::insert_n(Vec<%s>::It w, u32 n, const %s& v);\n'%(n,el,n,n,n)
def g(t):
    i,(a,k,s)=t; r=compf('8insert_nE',i,s.replace('#include "wkc2_gvector.h"',h),['-O2']); return a,k,bat.sc(bat.target(a),r[1]) if r!='x' else 999
if __name__=='__main__':
    J=[(a,k,txt(a,e,c,k)) for a,e,c in FL for k in range(40)]
    R=ThreadPool(4).map(g,list(enumerate(J))); print(ERR[:1])
    for a,e,c in FL:
        L=[x[2] for x in R if x[0]==a]; print(a,L)
        if 0 in L: open(S+'/qnext/sg_%s.cpp'%a,'w').write(txt(a,e,c,L.index(0)))
