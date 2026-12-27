exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b1bdb4.cpp').read(); s=s.replace('a = n; b = q; }','b = q; a = n; }'); V=[s]
P3=[' '.join(p) for p in itertools.permutations(('a = 0;','b = 0;','c = 0;'))]
for a1 in P3:
 for a2 in P3:
  V.append(re.sub(r'struct Ar \{.*\n',lambda m:'struct Ar { u32 a, b, c; Ar() { %s } };\nstruct A2 { u32 a, b, c; A2() { %s } };\n'%(a1,a2),s).replace('Ar m_16, m_28, m_40;','Ar m_16, m_28; A2 m_40;'))
go('00b1bdb4',V,'u2_00b1bdb4.cpp')
s=open(S+'/keep/hj_00b13c18.cpp').read(); V=[]
for pre in ('u32* y = (u32*)&n->b; u32* z = (u32*)&n->c; void* o = n->a;','void* o = n->a; u32* z = (u32*)&n->c; u32* y = (u32*)&n->b;','void* o = n->a; u32* y = (u32*)&n->b; u32* z = (u32*)&n->c;'):
  z=s.replace('void* o = n->a;',pre).replace('*(u32*)&n->b','*y').replace('*(u32*)&n->c','*z'); V+=[z]
  for sg in (0,1):
   for lp in (0,1):
    x=z
    if sg: x=x.replace('switch (t) {','switch ((s16)t) {')
    if lp: x=x.replace('while (fn_00ae4d4c(g, &t, &k, &l)) {','while (fn_00ae4d4c(g, &t, &k, &l) != 0) { ')
    x=re.sub(r'switch \(t\) \{.*\}\s*\}\s*\n','if (t <= 12 && ((1 << t) & 0xb90)) { if (fn_00ae4ec4(g, &v, 1, k, l)) fn_00b20fdc(o, *y, *z, t, v); } else fn_00ae4e2c(g, l); }\n',x) if 0 else x
    V.append(x)
go('00b13c18',V,'u2_00b13c18.cpp')
