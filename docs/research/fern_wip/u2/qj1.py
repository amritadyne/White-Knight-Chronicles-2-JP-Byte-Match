exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b1bdb4.cpp').read(); print(s)
P3=[' '.join(p) for p in itertools.permutations(('a = 0;','b = 0;','c = 0;'))]
V=[];N=[]
for n1 in ('Ar','xx'):
 for a1 in P3:
  for a2 in P3:
   for a3 in (P3 if n1=='xx' else [None]):
    if a3 is None:
      z=re.sub(r'struct Ar \{.*\n',lambda m:'struct Ar { u32 a, b, c; Ar() { %s } Ar(int) { %s } };\n'%(a1,a2),s).replace('Tx() {}','Tx() : m_40(1) {}')
    else: z=re.sub(r'struct Ar \{.*\n',lambda m:'struct Ar { u32 a, b, c; Ar() { %s } Ar(int) { %s } Ar(char*) { %s } };\n'%(a1,a2,a3),s).replace('Tx() {}','Tx() : m_28(1), m_40((char*)0) {}')
    V.append(z);N.append((a1,a2,a3))
r,D=bat.score('00b1bdb4',V,fl=['-O2']); 
for k in sorted(range(len(r)),key=lambda k:r[k])[:6]: print(r[k],N[k])
go('00b1bdb4',V,'u2_00b1bdb4.cpp')
