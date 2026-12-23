import os,sys,re
from dtt import show
H='#include "wkc2.h"\n\nvoid operator delete(void* p) throw() __asm__("fn_01056574");\n'
EX=lambda a,args='void*',t='':f'extern "C" void fn_{a}({args}){t};\n'
BS=lambda a,sz='',t='':f'struct Bs {{ virtual ~Bs(){t} __asm__("fn_{a}"); {sz}}};\n'
import re,struct
sys.path.insert(0,'tools')
from common import Original
import subprocess
_o=Original()
sys.path.insert(0,'tools/research')
_av=sys.argv; from shape_scan import fs as _F
import glob
def local(f,a):
    """does fn f call a without a nop after it (same file)?"""
    f=int(f,16); a=int(a,16)
    b=_o.read(f,_F[f])
    for i in range(0,len(b)-4,4):
        w=struct.unpack('>I',b[i:i+4])[0]
        if w>>26==18 and w&1:
            o=w&0x3fffffc
            if o&0x2000000: o-=0x4000000
            if f+i+o==a: return struct.unpack('>I',b[i+4:i+8])[0]not in (0x60000000,0xe8410028)
    return False
def D(a,s,sym='._ZN1DD0Ev',go=True,k=''):
    # dtor declared with an asm name and called locally: give it a stub body
    for m in list(re.finditer(r'struct (\w+)( : \w+)? \{[^}]*?~(\w+)\(\)( throw\(\))? __asm__\("fn_([0-9a-f]{8})"\)[^}]*\};\n',s)):
        if local(a,m[5]):
            s=s.replace(m[0],m[0].replace('fn_'+m[5],'stub_'+m[5])+f'__attribute__((noinline)) {m[1]}::~{m[1]}(){m[4] or ""} {{ {'__asm__("");' if m[4] else "stub_any();"} }}\n')
    for m in list(re.finditer(r'extern "C" (\w+\*?) fn_([0-9a-f]{8})\(([^)]*)\)( throw\(\))?;\n',s)):
        if local(a,m[2]):
            ar=', '.join(x.strip()+f' p{i}' for i,x in enumerate(m[3].split(',')))
            s=s.replace(m[0],f'extern "C" {m[1]} __attribute__((noinline)) stub_{m[2]}({ar}){m[4] or ""} {{ '+('__asm__("");' if m[4] else 'stub_any();')+(' return 0;' if m[1]!='void' else '')+' }\n').replace('fn_'+m[2],'stub_'+m[2])
    open(f'build/try/dt/{a}{k}.cpp','w').write((H if 'wkc2_ref.h' not in s else '')+('extern "C" void stub_any();\n' if 'stub_any' in s else '')+s+f'// as {sym} {a}\n')
    if go: show(f'build/try/dt/{a}{k}.cpp',int(os.environ.get('LIM','500')))

def DP(a,s,stmts,sym='._ZN1DC1Ev',mx=130):
    """try the orders of statements at @P@"""
    import itertools
    from dtt import best
    for p in itertools.islice(itertools.permutations(stmts),mx):
        if best.get(a)==100: break
        D(a,s.replace('@P@',' '.join(p)),sym)
