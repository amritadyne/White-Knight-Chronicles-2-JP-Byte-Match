# noise.py ADDR : apply single and pair changes that alter only the number of temporaries
exec(open('/tmp/claude-0/h1516.py').read().split("def srch")[0])
import sys
def noise(s):
  h=s.index('#include "wkc2.h"')+17; H,b=s[:h],s[h:]
  M=[]
  for m in re.finditer(r'\bint\b',b): M.append((m.start(),m.end(),'u32')); 
  for m in re.finditer(r'\bu32\b',b): M.append((m.start(),m.end(),'int'))
  for m in re.finditer(r'\bvoid\* (?=p\b|o\b|own\b)',b): M.append((m.start(),m.end(),'char* '))
  for m in re.finditer(r'\(this, ([01])\)',b): M.append((m.start(),m.end(),'(this, (bool)%s)'%m[1])); M.append((m.start(),m.end(),'(this, %su)'%m[1])); 
  for m in re.finditer(r'\bvoid (?=(stub|fn)_)',b): M.append((m.start(),m.end(),'int '))
  for m in re.finditer(r'\{ (?=\w+\()',b): M.append((m.start(),m.end(),'{ int zz = 0; '))
  for m in re.finditer(r'(\w+)\(this(?=[,)])',b): M.append((m.start(),m.end(),m[1]+'(&*this')) 
  for w in sorted(set(re.findall(r'\b(?:u32|int|u8|bool) \w+(?=[,);])',b))):
    ty,nm=w.split(); q=[m for m in re.finditer(r'\b'+w+r'\b',b)]
    if len(q)>1:
      for t2 in ('u32','int'):
        if t2!=ty: M.append([(m.start(),m.end(),t2+' '+nm) for m in q])
  # temporaries: x->f = E;  ->  through a local; comparisons
  for m in re.finditer(r'if \((\w+)\)',b): M.append((m.start(),m.end(),'if (%s != 0)'%m[1]))
  for m in re.finditer(r'= 0;',b): M.append((m.start(),m.end(),'= (0, 0);'))
  for m in re.finditer(r'\bthis->',b): M.append((m.start(),m.end(),''))
  M=[x if isinstance(x,list) else [x] for x in M]
  return H,b,M
def app(b,ms):
  for a,e,r in sorted(ms,reverse=True): b=b[:a]+r+b[e:]
  return b
if __name__=='__main__':
 for ad in sys.argv[1:]:
  s=open(f'build/heron/uk/{ad}.cpp').read(); H,b,M=noise(s); base=sc(s)
  J=M
  with ThreadPoolExecutor(4) as ex: Z=sorted(zip(ex.map(lambda q:sc(H+app(b,q)),J),range(len(J))))
  print(ad,base,len(J),[z[0] for z in Z[:10]],[(b[x[0]-25:x[0]],x[2]) for z in Z[:3] for x in J[z[1]]][:4])
  if Z[0][0]<base: open(f'build/heron/uk/{ad}.cpp','w').write(H+app(b,J[Z[0][1]]))
