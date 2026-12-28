"""ref.py NAME [N]: print the fnv_decomp function whose // pdb: line names NAME"""
import os,re,sys
R='/home/user/momusdigital/fnv_decomp/src'; nm=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 120; k=0
for d,_,ff in os.walk(R):
  for f in ff:
    if not f.endswith('.cpp'): continue
    L=open(d+'/'+f,errors='replace').read().split('\n')
    for i,l in enumerate(L):
      if re.match(r'// pdb: '+re.escape(nm)+r'( |$)',l):
        print('=====',f,i+1); j=i
        while j<len(L) and not L[j].startswith('}'): j+=1
        print('\n'.join(x[:200] for x in L[i:min(j+1,i+n)] if not x.startswith('//'))); k+=1
print(k,'found')
