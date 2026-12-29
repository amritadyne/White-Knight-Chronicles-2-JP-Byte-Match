import re,sys
from pathlib import Path
R='struct Root { virtual ~Root() {} virtual void k(); };\n'
def t(name, addrs, ext='', stubs='', head='', body='', as_='', flags=''):
    """ext: '46278(void*) ...' ; stubs: '@b27(void* p) ...' separated by ;"""
    s='// for: %s\n// game\n'%addrs+('// flags: %s\n'%flags if flags else '')+'#include "wkc2.h"\nextern "C" void stub_any();\n'
    for x in [x.strip() for x in ext.split(';') if x.strip()]:
        m=re.match(r'(?:(\S+) )?(@b\d+|[0-9a-f]{4,8})\((.*)\)( throw\(\)| @\{.*@\})?$',x); r,a,p,th=m.groups()
        s+='extern "C" %s fn_%s(%s)%s;\n'%(r or 'void',a if a[0]=='@' else a.zfill(8),p,th or '')
    for x in [x.strip() for x in stubs.split(';') if x.strip()]:
        m=re.match(r'(?:(\S+) )?(@b\d+|[0-9a-f]{4,8})\((.*)\)$',x); r,a,p=m.groups()
        s+='extern "C" %s __attribute__((noinline)) stub_%s(%s) { @{stub_any();@|__asm__("");@} %s}\n'%(r or 'void',a if a[0]=='@' else a.zfill(8),p,'return 0; ' if r else '')
    s+=head.strip('\n')+('\n' if head else '')+'//BODY\n'+body.strip('\n')+'\n'
    for x in [x for x in as_.split() if x]: s+='// as %s @A\n'%x
    Path('build/try/g/%s.cpp'%name).write_text(s)
E0='struct Em { ~Em() {} };\n'
C1='._ZN10D_@AC1Ev'; D1='._ZN10D_@AD1Ev'
import re as _re
def menu(name, addrs, strfn, fields, body, ext='', stubs=''):
    """CMenu constructor: first vtable store through a, the rest through a, its twin or this.
    body: `$` the object pointer, `#` the object as an argument; one statement a line, PERM block after the copy"""
    P='@{tp(a)@|a@}'; Q='@{(void*)a@|(void*)this@|(void*)tp(a)@}'
    b=_re.sub(r'\$(?=->)',P,body).replace('#',Q)
    st='{ @{vptr@|void*@} vp; char name[31]; u8 z; %s };'%fields
    head='''typedef void* __attribute__((may_alias)) vptr;
extern "C" int fn_%s(void*, const void*, int);
extern char vt_0135dbe0[];
#define AI __attribute__((always_inline))'''%strfn
    st2='{ vptr vp; char name[31]; u8 z; %s };'%fields
    bd='''extern char vt_@A[];
struct A_@A %s
struct A2_@A %s
static inline A2_@A* tp(A_@A* p) { return (A2_@A*)p; }
struct Cb_@A { AI Cb_@A(A_@A* a) { a->vp = vt_0135dbe0; tp(a)->vp = vt_@A; fn_%s(@{tp(a)@|a@}->name, @S0, 32); } AI ~Cb_@A() { FIELD(void*, this, 0) = vt_0135dbe0; } };
struct Cu_@A : Cb_@A { static void* operator new(__SIZE_TYPE__, void* p) { return p; } AI Cu_@A(A_@A* a) : Cb_@A(a) {
%s
} };
extern "C" void fn_@A(A_@A* a) { new ((void*)a) Cu_@A(a); }'''%(st2,st2,strfn,b.strip('\n'))
    t(name,addrs,ext,stubs,head,bd)
MS='extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_%s");\n'
TAB='struct Tab { u32 m[16]; void clear() { '+' '.join('m[%d] = 0;'%i for i in range(16))+' } };\n'
def Y(c='00bc8bc0',d='00bc8bb0',f='00bc8ba0'):
    return '''struct Bs { char p[264]; Bs() __asm__("fn_%s"); virtual ~Bs() __asm__("fn_%s"); virtual void k(); void fin() { fn_%s(this); } };
struct X : Bs { @{X*@|void*@} self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
'''%(c,d,f)
def perm(x): return '//PERM{\n'+'\n'.join(y.strip()+';' for y in x.split(';') if y.strip())+'\n//}\n'
SZ={'u8':1,'char':1,'bool':1,'u16':2,'short':2,'u32':4,'int':4,'float':4,'void*':4,'u64':8,'Tab':64,'vf4':16}
import re as _r
def F(spec, off=4, sizes={}):
    """Members from `OFF TYPE [NAME]` items separated by `;`. TYPE `a|b` = alternatives, `T*N` = array,
    `lit` lines `OFF {text} SIZE` go in as they are. Unnamed: fOFF."""
    out=[]; sz=dict(SZ,**sizes)
    for x in [x.strip() for x in spec.split(';') if x.strip()]:
        m=_r.match(r'(\d+) \{(.*)\} (\d+)$',x,_r.S)
        if m: o,b,n=int(m.group(1)),m.group(2).replace(',,',';'),int(m.group(3)); d=b
        else:
            w=x.split(); o=int(w[0]); ty=w[1]; k=1
            nm=w[2] if len(w)>2 else 'f%d'%o
            a=_r.match(r'(.*?[^*|])\*(\d+)$',ty)
            if a: ty,k=a.group(1),int(a.group(2))
            al=ty.split('|'); n=sz[al[0]]*k
            d=('@{'+'@|'.join(al)+'@}' if len(al)>1 else al[0])+' '+nm+('[%d]'%k if a else '')+';'
        if o<off: raise ValueError('overlap at %d (%d)'%(o,off))
        if o>off: out.append('char p%d[%d];'%(off,o-off))
        out.append(d); off=o+n
    return ' '.join(out)
def Z(names): return perm(';'.join(x if '=' in x or '(' in x else 'f%s=0'%x for x in names.replace(';',' ; ').split(' ; ')[0].split()))
