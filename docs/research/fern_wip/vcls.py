"""vector statements as operators of a class"""
import re
from vmath import _args
CLS={'V':'''extern "C++" {
struct vm_v {
    vf4 m;
    inline vm_v() {}
    inline vm_v(vf4 v) : m(v) {}
    inline vm_v(const vm_v& o) { m = o.m; }
    inline vm_v& operator=(const vm_v& o) { m = o.m; return *this; }
    inline vm_v operator+(const vm_v& o) const { return vm_v(vec_add(m, o.m)); }
    inline vm_v operator-(const vm_v& o) const { return vm_v(vec_sub(m, o.m)); }
    inline vm_v operator*(const vm_v& o) const { return vm_v(vec_madd(m, o.m, VF4(0.0f))); }
    inline vm_v& operator+=(const vm_v& o) { *this = *this + o; return *this; }
};
}
'''}
CLS['W']=CLS['V'].replace('operator+(const vm_v& o)','operator+(vm_v o)').replace('operator-(const vm_v& o)','operator-(vm_v o)').replace('operator*(const vm_v& o)','operator*(vm_v o)').replace('operator+=(const vm_v& o)','operator+=(vm_v o)')
CLS['X']=CLS['V'].replace(' : m(v) {}',' { m = v; }')
PL=re.compile(r'(?:\(\(vec\*\)\([^;]*\)\)\[\d+\]|FIELD\(vec, .*, -?\d+\)|\w+->f_[0-9a-f]+|l\.f_[0-9a-f]+|\(&\w+\)->f_[0-9a-f]+)')
Z=('(vector float){0, 0, 0, 0}','(vector float){0.0f, 0.0f, 0.0f, 0.0f}','VF4(0.0f)')
def conv(e,vars_):
    e=e.strip()
    m=re.match(r'(vec_add|vec_sub|vec_madd|\w+)\(',e)
    if m:
        end,a=_args(e,m.end()-1)
        if end==len(e)-1:
            if m[1]=='vec_add' and len(a)==2: return f'({conv(a[0],vars_)} + {conv(a[1],vars_)})'
            if m[1]=='vec_sub' and len(a)==2: return f'({conv(a[0],vars_)} - {conv(a[1],vars_)})'
            if m[1]=='vec_madd' and len(a)==3:
                p=f'({conv(a[0],vars_)} * {conv(a[1],vars_)})'
                if a[2] in Z: return p
                return f'vm_v(vec_madd({inner(a[0],vars_)}, {inner(a[1],vars_)}, {inner(a[2],vars_)}))'
            if m[1].startswith('vec_') or m[1]!='FIELD': return 'vm_v('+m[1]+'('+', '.join(inner(x,vars_) for x in a)+'))'
    if PL.fullmatch(e): return f'(*(vm_v*)&{e})'
    if re.fullmatch(r'v\d+',e) and e in vars_: return e
    return f'vm_v({e})'
def inner(e,vars_):
    e=e.strip()
    if re.fullmatch(r'v\d+',e) and e in vars_: return e+'.m'
    if PL.fullmatch(e): return e
    m=re.match(r'(vec_\w+|dot3|dot4|cross3|\w+f4|hk_\w+)\(',e)
    if m:
        end,a=_args(e,m.end()-1)
        if end==len(e)-1: return m[1]+'('+', '.join(inner(x,vars_) for x in a)+')'
    return re.sub(r'\bv\d+\b',lambda q:q[0]+'.m' if q[0] in vars_ else q[0],e)
def classes(x):
    vars_=set(re.findall(r'(?m)^ +vector float (v\d+);',x))
    if '&v' in re.sub(r'&&','',x) and re.search(r'(?<!&)&v\d+\b',x): return None
    out=[]; hit=0
    for l in x.split('\n'):
        d=re.fullmatch(r'( +)vector float (v\d+);',l)
        if d: out.append(f'{d[1]}vm_v {d[2]};'); continue
        m=re.fullmatch(r'( +)(.*?) = (.*);',l)
        if m and (m[2] in vars_ or PL.fullmatch(m[2])) and ('vec' in l or 'v' in m[3]):
            r=conv(m[3],vars_); left=m[2] if m[2] in vars_ else f'*(vm_v*)&{m[2]}'
            out.append(f'{m[1]}{left} = {r};'); hit+=1; continue
        m=re.fullmatch(r'( +)vadd_to\((.*)\);',l)
        if m:
            _,a=_args('('+m[2]+')',0)
            if len(a)==2: out.append(f'{m[1]}*(vm_v*){re.sub(chr(94)+chr(92)+"(vf4"+chr(92)+"*"+chr(92)+")","",a[0])} += {conv(a[1],vars_)};'); hit+=1; continue
        if re.search(r'\bv\d+\b',l): l=re.sub(r'\bv\d+\b',lambda q:q[0]+'.m' if q[0] in vars_ else q[0],l)
        out.append(l)
    return '\n'.join(out) if hit else None
def one(text,k):
    i=re.search(r'(?m)^[^\n;{}]*\bfn_[0-9a-f]{8}\([^;{}]*\) \{$',text[::1])
    ms=[m for m in re.finditer(r'(?m)^\S[^\n;]*\bfn_[0-9a-f]{8}\([^;\n]*\) \{$',text)]
    if not ms: return None
    a=ms[-1].start(); b=classes(text[a:])
    if b is None: return None
    h=text[:a]
    if 'wkc2_vmath.h' not in h: h+='#include "wkc2_vmath.h"\n'
    return h+CLS[k]+b
if __name__=='__main__':
    import sys,os,pickle; from h33 import *; from common import load_functions
    F=load_functions(); r=pickle.load(open(os.environ['S']+'/vl.pkl','rb')); r.update(pickle.load(open(os.environ['S']+'/vl.pkl1','rb')))
    M=set(int(l[:8],16) for l in open('/home/user/land/build/check_base26.log') if ' MATCH' in l)
    B={}
    for (a,k),(v,x,e) in r.items():
        if a not in M and not e: B.setdefault(a,[]).append((v,len(x),k,x))
    lim=int(sys.argv[1]); from multiprocessing import Pool
    A=sorted((a for a in B if min(B[a])[0]<lim),key=lambda a:min(B[a])[0]); print(len(A),flush=True)
    G=[]; N=0; NE=0
    for a in A:
        T={}
        seen=set()
        for v,_,k,x in sorted(B[a])[:8]:
            for c in CLS:
                y=one(x,c)
                if y and y not in seen: seen.add(y); T[k+'/'+c]=y
        if not T: continue
        R=sorted(E3(a,T)); N+=1; b0=min(B[a])[0]
        if R[0][0]>=9e8: NE+=1; (NE<6 and print('%08x'%a,R[0][1],[l for l in re.findall(r'error: .*',R[0][2])][:2],[q for q in T[R[0][1]].split(chr(10)) if 0]))
        if R[0][0]<b0: G.append((R[0][0],'%08x'%a,b0,R[0][1])); 
        if R[0][0]==0:
            open(os.environ['S']+f'/ok2/{a:08x}.cpp','w').write(T[R[0][1]]); print('EXACT %08x'%a,R[0][1],flush=True)
    
    print(N,'errors',NE,sorted(G)[:60])
