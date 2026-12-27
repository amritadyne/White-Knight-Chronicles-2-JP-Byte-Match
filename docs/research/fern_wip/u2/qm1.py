exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b1bdb4.cpp').read(); V=[]
s=re.sub(r'Tx\(\) : m_40\(1\) \{\}','Tx() {}',s)
for px in ('b = 0; a = 0;','a = 0; b = 0;'):
 for pt in ('u32 a; char* b','char* a; char* b','u32 a; u32 b_; '):
  if 'b_' in pt: continue
  for ar in itertools.permutations(('a = 0;','b = 0;','c = 0;')):
   for ty in ('u32 a, b; void* c;','u32 a; void* b; u32 c;','void* a; u32 b, c;'):
    for no in (0,1):
     z=re.sub(r'struct Ar \{.*\n',lambda m:'struct Ar { %s Ar() { %s } };\n'%(ty,' '.join(ar)),s)
     z=re.sub(r'Px\(\) \{[^}]*\}','Px() { %s }'%px,z)
     if no: z=z.replace('struct Tx : NO','struct N2 : NO { virtual void k(); N2() {} };\nstruct Tx : N2') if 'NO' in z else z
     V.append(z)
go('00b1bdb4',V,'u2_00b1bdb4.cpp')
