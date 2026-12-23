"""fam.py: solve(addr, struct M body, [structs], signature, body). In the body:
  @D,H,N,R@  allocate N records of type R from H into D (every known helper form)
  bool members written `flag` are tried as u8 and bool; stubs as plain/pure."""
import re
exec(open(__import__('os').environ['S']+'/h138.py').read().split('# 437914')[0])
X='extern "C" { int fn_00041b4c(Value*); char* fn_00041bd0(Value*); float fn_00041b94(Value*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
V0='#include "wkc2.h"\nstruct Value { int type, value; };\n'
GET='static inline void* get(void* h, u32 s) { if (s == 0) return 0; return fn_00031c3c(h, s, 16, 0); }\n'
A={'zget_s':'u32 s = N * sizeof(R); D = (R*)get(H, s); if (s) fn_00bc2f30(D, 0, s);',
'zget_d':'u32 s = N * sizeof(R); D = (R*)get(H, s); if (D) fn_00bc2f30(D, 0, s);',
'zget_':'u32 s = N * sizeof(R); D = (R*)get(H, s); fn_00bc2f30(D, 0, s);',
'a_raw':'u32 s = N * sizeof(R); D = (R*)fn_00031c3c(H, s, 16, 0); fn_00bc2f30(D, 0, s);',
'a_raw_d':'u32 s = N * sizeof(R); D = (R*)fn_00031c3c(H, s, 16, 0); if (D) fn_00bc2f30(D, 0, s);',
'a_rawn':'D = (R*)fn_00031c3c(H, N * sizeof(R), 16, 0); fn_00bc2f30(D, 0, N * sizeof(R));',
'a_rawn_d':'D = (R*)fn_00031c3c(H, N * sizeof(R), 16, 0); if (D) fn_00bc2f30(D, 0, N * sizeof(R));',
'n0':'if (N == 0) { D = 0; } else { D = (R*)fn_00031c3c(H, N * sizeof(R), 16, 0); fn_00bc2f30(D, 0, N * sizeof(R)); }',
'n0s':'if (N == 0) { D = 0; } else { u32 s = N * sizeof(R); D = (R*)fn_00031c3c(H, s, 16, 0); fn_00bc2f30(D, 0, s); }',
's0':'u32 s = N * sizeof(R); if (s == 0) { D = 0; } else { D = (R*)fn_00031c3c(H, s, 16, 0); fn_00bc2f30(D, 0, s); }',
's1':'u32 s = N * sizeof(R); if (s) { D = (R*)fn_00031c3c(H, s, 16, 0); fn_00bc2f30(D, 0, s); } else { D = 0; }',
's1d':'u32 s = N * sizeof(R); if (s) { D = (R*)fn_00031c3c(H, s, 16, 0); if (D) fn_00bc2f30(D, 0, s); } else { D = 0; }',
'n0d':'if (N == 0) { D = 0; } else { u32 s = N * sizeof(R); D = (R*)fn_00031c3c(H, s, 16, 0); if (D) fn_00bc2f30(D, 0, s); }',
's0d':'u32 s = N * sizeof(R); if (s == 0) { D = 0; } else { D = (R*)fn_00031c3c(H, s, 16, 0); if (D) fn_00bc2f30(D, 0, s); }',
}
def solve(addr,types,sig,body,stubs='',top=2,extra=()):
    T={}
    for (k,a),n,bl,p in itertools.product(A.items() if '@' in body else [('',"")],('int','u32') if 'NT ' in body+types else ('int',),('u8','bool') if 'flag ' in types else ('u8',),('','p') if stubs else ('',)):
        def exp(m):
            D,H,N,R=[z.strip() for z in m[1].split(',')]
            return '{ '+re.sub(r'\b[DHNR]\b',lambda q:{'D':D,'H':H,'N':N,'R':R}[q[0]],a)+' }' if body.count('@')>2 else re.sub(r'\b[DHNR]\b',lambda q:{'D':D,'H':H,'N':N,'R':R}[q[0]],a)
        b=re.sub(r'@([^@]*)@',exp,body); st=stubs.replace('ATT','noinline, pure' if p else 'noinline')
        T[f'{k}|{n}|{bl}|{p}']=V0+types.replace('flag ',bl+' ').replace('NT ',n+' ')+'extern M_* M;\n'+X+(GET if 'get(' in b else '')+'extern "C" {\n'+st+f'{sig} {{\n{b.replace("NT ",n+" ")}\n}}\n}}\n'
    return sv(addr,T,top)
_solve=solve
import os,subprocess
def solve(addr,*a,**k):
    r=_solve(addr,*a,**k)
SZ={'char':1,'u8':1,'bool':1,'flag':1,'short':2,'u16':2,'int':4,'u32':4,'float':4,'NT':4,'State':4}
def L(name,*f,size=0,sizes={}):
    """L('M_','8 void* heap','16 int n'): struct with padding"""
    at=0; out=''; n=0
    for x in f:
        o,ty,nm=x.split(' ',2) if isinstance(x,str) else x; o=int(o)
        if o>at: out+=f' char p[{o-at}];' if n==0 else f' char p{n}[{o-at}];'; n+=1
        m=re.search(r'\[(\d+)\]',nm); k=int(m[1]) if m else 1
        out+=f' {ty} {nm};'; at=o+k*(4 if ty.endswith('*') else SZ.get(ty,sizes.get(ty,4)))
    if size>at: out+=f' char p{n}[{size-at}];'
    return f'struct {name} {{{out} }};\n'
def R(n,k='Rec'): return f'struct {k} {{ char b[{n}]; }};\n'
def st(a,sig,r='int'): return f'static __attribute__((ATT)) {r} stub_{a}({sig}) {{ asm(""); return ({r})1; }}\n'
_s2=_solve
def solve(addr,types,sig,body,stubs='',top=1,verbose=1):
    """alternatives: {{a||b}} in types or body"""
    parts=re.split(r'\{\{(.*?)\}\}',types+'\x01'+body,flags=re.S); alts=[p.split('||') if i%2 else [p] for i,p in enumerate(parts)]
    TT={}
    for ch in itertools.product(*[range(len(a)) for a in alts]):
        x=''.join(a[c] for a,c in zip(alts,ch)); ty,b=x.split('\x01')
        for (k,al),n,bl,p in itertools.product(A.items() if '@' in b else [('',"")],('int','u32') if 'NT ' in b+ty else ('int',),('u8','bool') if 'flag ' in ty else ('u8',),('','p') if stubs else ('',)):
            def ex(m):
                q=[z.strip() for z in m[1].split(',')]; q=dict(zip('DHNR',q))
                return re.sub(r'\b[DHNR]\b',lambda g:q[g[0]],al)
            b2=re.sub(r'@([^@]*)@',ex,b); s2=stubs.replace('ATT','noinline, pure' if p else 'noinline')
            TT[f'{"".join(str(c) for a,c in zip(alts,ch) if len(a)>1)}|{k}|{n}|{bl}|{p}']=V0+ty.replace('flag ',bl+' ').replace('NT ',n+' ')+'extern M_* M;\n'+X+(GET if 'get(' in b2 else '')+'extern "C" {\n'+s2+f'{sig} {{\n{b2.replace("NT ",n+" ")}\n}}\n}}\n'
    import io,contextlib
    f=io.StringIO()
    with contextlib.redirect_stdout(f): sv(addr,TT,top)
    l=f.getvalue().split('\n')[0]; print('%08x'%addr,l[:150],len(TT),flush=True)
def perm(*x): return '{{'+'||'.join(' '.join(p) for p in itertools.permutations(x))+'}}'
G='if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '
HP=G
import struct as _st
from common import Original,load_functions
_o=Original(); _F=load_functions()
def rt(a):
    w=_st.unpack('>%dI'%(_F[a]//4),_o.read(a,_F[a]//4*4))
    return 'int' if any(x>>26==31 and (x>>1&0x3ff)==986 and (x>>16&31)==3 for x in w) else 'bool'
_s3=solve
def go1(a,types,args,body,stubs='',**k):
    try: _s3(a,types,f'{rt(a)} fn_{a:08x}({args})',body.replace('IV','fn_00041b4c'),stubs,**k)
    except Exception as e: print('%08x'%a,'ERR',repr(e)[:200])
V1='Value* a'; V2='Value* a, int n'
LOOP='for (int i = 0; i < {{n||n}}; i++) '
def lp(n,dst): return '{{'+'||'.join([f'for (int i = 0; i < {n}; i++) {dst} = IV(&a[i]);',f'for (int i = 0; i < {n}; i++) {dst} = IV(a++);',f'for (u32 i = 0; i < {n}; i++) {dst} = IV(a++);',f'for (int i = 0; i < {n}; i++) {dst} = IV(a + i);'])+'}}'

def W2(b): return '{{if (M->mode) { Rec* r = &M->r2[M->n2]; '+b+' } else { Rec* r = &M->r1[M->n1]; '+b+' } return 1;||if (M->mode) { Rec* r = &M->r2[M->n2]; '+b+' return 1; } Rec* r = &M->r1[M->n1]; '+b+' return 1;||Rec* r; if (M->mode) r = &M->r2[M->n2]; else r = &M->r1[M->n1]; '+b+' return 1;||Rec* r = M->mode ? &M->r2[M->n2] : &M->r1[M->n1]; '+b+' return 1;||Rec* r = cur(); '+b+' return 1;||if (M->mode) { '+b.replace('r->','M->r2[M->n2].')+' } else { '+b.replace('r->','M->r1[M->n1].')+' } return 1;}}'
CUR='static inline Rec* cur() { return M->mode ? &M->r2[M->n2] : &M->r1[M->n1]; }\n'
M2=L('M_','8 {{int||u8}} mode','20 int n1','24 Rec* r1','36 int n2','40 Rec* r2')
SZ['Any']=4; SZ['short']=2; SZ['P']=8
U='union Any { int i; char c[4]; };\n'
P8='struct P { int a, b; };\n'
Any8='struct Any { char i; };\n'
