import os,sys,re;S=os.environ['S']
ST=eval(os.environ.get('ST','{}')); A=sys.argv[1:]; sys.argv=['x','1','1']
from vax import *
src=open(S+'/u2/pkg.py').read()
h=open(S+'/inc/wkc2_gstring.h').read(); EX=h[h.index('namespace std {'):].replace('#endif','')
VT={'p':'struct %s { u16 a, b; %s(const %s& o) : a(o.a), b(o.b) {} };','q':'struct %s { u8 a, b; u16 c; %s(const %s& o) : a(o.a), b(o.b), c(o.c) {} };'}
FN={'00c2fec0':('p',1),'00c303bc':('p',1),'00c30a08':('p',1),'00c31f48':('p',0),'00c32b8c':('q',0),'00c3175c':('p',0)}
def gen(a,c,vt=None):
    k,cc=FN[a]; H2=H
    if cc: H2=H2.replace('  Bs(const Bs& s) { T::tidy(this, false, 0); assign(s, 0, (u32)-1); }','  Bs(const Bs& s) __asm__("fn_00c2fbd0");'); assert 'fn_00c2fbd0' in H2
    w=mk(c).replace('void xlen() const __asm__("fn_00c3118c");','void xlen() const { throw std::length_error("vector<T> too long"); }').replace('T tmp(v, typename T::Inl());','T tmp(v);')
    n='E_'+a; V=(vt or VT[k]).replace('%s',n)
    return H2+w+V+'\ntemplate void Vec<%s>::insert_n(Vec<%s>::It w, u32 n, const %s& v);\n'%(n,n,n)
if __name__=='__main__':
    B=dict((k,0) for k in AX); B.update(ST)
    for a in A:
        s=gen(a,B); open(S+'/vp_%s.cpp'%a,'w').write(s); r=compf('8insert_nE',1,s,['-O2']); T=bat.target(a); print(a,len(T),(bat.sc(T,r[1]),len(r[1])) if r!='x' else ERR[-1])
