exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b1bdb4.cpp').read(); V=[]
for px in ('b = 0; a = 0;','a = 0; b = 0;'):
 for ar in itertools.permutations(('a = 0;','b = 0;','c = 0;')):
  for no in (0,1):
   for ty in ('u32 a, b, c','u32 a, b; char* c','char* a; u32 b, c'):
    z=re.sub(r'Px\(\) \{[^}]*\}','Px() { %s }'%px,s); z=re.sub(r'struct Ar \{ u32 a, b, c; Ar\(\) \{[^}]*\}','struct Ar { %s; Ar() { %s }'%(ty,' '.join(ar)),z)
    if no: z=z.replace('struct Tx : NB','struct NO : NB { virtual void k(); NO() {} };\nstruct Tx : NO')
    V.append(z)
go('00b1bdb4',V,'u2_00b1bdb4.cpp')
