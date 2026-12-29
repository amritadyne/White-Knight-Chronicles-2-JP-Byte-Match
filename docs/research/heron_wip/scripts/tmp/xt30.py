import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
from multiprocessing import Pool
s=open('build/heron/uk/00959648.cpp').read(); i=s.rindex('extern "C" void fn_00959648'); print(ns(s)); print(s[i:i+500]); H=s[:i]
H=H.replace('extern "C" { extern G2*','struct N; extern "C" { extern G2*',1)
J=[]
nm='xyz'
pre={'a':('N* n = fn_00bcc770(a->k276);','float* f = n->g;'),'b':('N* n = fn_00bcc770(a->k276); N* n2 = n;','float* f = n2->g;'),'c':('N* n = fn_00bcc770(a->k276); char* c = (char*)n;','float* f = (float*)(c + 16);'),'d':('N* n = fn_00bcc770(a->k276);','V3* f = &((N3*)n)->g;')}
H=H.replace('struct F3 {','struct V3 { float x, y, z; float& operator[](int i) { return (&x)[i]; } void s(float a, float b, float c) { x = a; y = b; z = c; } }; struct N3 { u32 a, b, c, d; V3 g; }; struct F3 {',1)
for k,(p,f) in pre.items():
  for P in itertools.permutations(range(3)):
    acc={}
    for m in range(3):
      A=lambda i:(f'n->g[{i}]' if (m==1 and i==0) or m==2 else (f'(*f)[{i}]' if k=='d' else f'f[{i}]'))
      for tmp in (0,1,2):
        if tmp==0: b=' '.join(f'{A(i)} = vec_extract(v, {i}) + e->{nm[i]};' for i in P)
        if tmp==1: b=' '.join(f'float {nm[i]} = vec_extract(v, {i});' for i in P)+' '+' '.join(f'{A(i)} = {nm[i]} + e->{nm[i]};' for i in range(3))
        if tmp==2: b=' '.join(f'float {nm[i]} = vec_extract(v, {i}) + e->{nm[i]};' for i in P)+' '+' '.join(f'{A(i)} = {nm[i]};' for i in range(3))
        for fp in (0,1):
          body=f'extern "C" void fn_00959648(vector float v) {{ A2b* a = g_014a54b8->k108->k8; void* p = a->k96; void* q = a->k100; {p} if (n) {{ N2* e; '+(f if fp else '')+' if (n->c) e = fn_00bcc5d0(q, (void*)n->c, n->a); else e = fn_00bcc5c0(p, n->a); if (e) { '+('' if fp else f)+' '+b+' } } }\n'
          J.append((H+body,k,P,m,tmp,fp))
S=Pool(4).map(ns,[j[0] for j in J]); o=sorted(range(len(J)),key=lambda q:S[q]); print([(S[q],)+J[q][1:] for q in o[:6]]); open('build/heron/uk/00959648.cpp','w').write(J[o[0]][0])
