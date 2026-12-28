import re,itertools
def expand(t,a):
  "expand a hk_leads template: list of (source, note)"
  t=t.replace('@A',a); out=[]
  parts=re.split(r'(@\{.*?@\}|//PERM\{.*?//\})',t,flags=re.S); ch=[]
  for p in parts:
    if p.startswith('@{'): ch.append(p[2:-2].split('@|'))
    elif p.startswith('//PERM{'):
      L=[x for x in p[7:-3].strip().split('\n') if x.strip()]; ch.append(['\n'.join(q) for q in itertools.permutations(L)])
    else: ch.append([p])
  for idx in itertools.product(*[range(len(c)) for c in ch]):
    out.append((''.join(c[i] for c,i in zip(ch,idx)),'_'.join(str(i) for c,i in zip(ch,idx) if len(c)>1)))
  return out
