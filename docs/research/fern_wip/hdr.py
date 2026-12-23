import subprocess,sys,re,os
from randperm import *
import randperm as R_, permute as P
from common import *
HD=open('include/wkc2_vmath.h').read()
A='    inline vm_mat4(const vm_mat4& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; }\n'
B='    inline vm_mat4& operator=(const vm_mat4& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; return *this; }\n'
C='    inline vm_vec4(const vm_vec4& o) { m = o.m; }\n'
D='    inline vm_vec4& operator=(const vm_vec4& o) { m = o.m; return *this; }\n'
assert all(x in HD for x in (A,B,C,D))
o=Original();F=load_functions()
def run(cases,src):
    t={}; import itertools
    for k,rep in cases.items():
        h=HD
        for x,y in rep: assert x in h; h=h.replace(x,y)
        for a,b in src.items(): t[f'{a:08x} {k}']='#include "wkc2.h"\nextern "C" {\n'+h+b+'\n}\n'
    r=compile_texts(t,{k:P.flags_at(int(k[:8],16)) for k in t})
    for k,q in r.items():
        a=int(k[:8],16)
        if isinstance(q,str) or q is None: print(k,'ERR',(q or '')[:200]); continue
        ob=Object(q)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{a:08x}':
                s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); print(k,0 if s[2] else s[0])
