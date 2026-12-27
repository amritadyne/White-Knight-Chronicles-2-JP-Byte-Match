exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import bat,collections
F=[]
for ty in ('int','u32'):
 for rt in ('int','u32'):
  A={'a':'((x >> 24) & 0xff)' if ty=='int' else '(x >> 24)','b':'((x >> 8) & 0xff00)','c':'((x << 8) & 0xff0000)','d':'(x << 24)'}
  for p in itertools.permutations('abcd'):
   w,x,y,z=[A[c] for c in p]
   F.append((ty,rt,''.join(p),'static inline %s le(%s x) { return %s | %s | %s | %s; }\n'%(rt,ty,w,x,y,z)))
   F.append((ty,rt,''.join(p)+'()','static inline %s le(%s x) { return (%s | %s) | (%s | %s); }\n'%(rt,ty,w,x,y,z)))
R={}
for a in ('00a9360c','00a93794','00a949cc','00a96f20','00a95398'):
  s=open(S+'/keep/hj_%s.cpp'%a).read(); m=re.search(r'static inline [^\n;{]*\ble\(u32 (\w+)\) \{[^\n}]*<< 24[^\n}]*\}\n?',s)
  v=[s.replace(m[0],f[3]) for f in F]; sc,D=bat.score(a,v); b=min(sc); R[a]=sc
  print(a,b,[F[i][:3] for i in range(len(F)) if sc[i]==b][:12]); i=sc.index(b)
  if b==0: open(S+'/gm/u2_%s.cpp'%a,'w').write(v[i])
  else: bat.show(a,D[i],110)
