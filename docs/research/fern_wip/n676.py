import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n671 import *
t,sy=mk('01037248','u16','01034b60','Bs<E>&',BB['0'],h=ai(DV['x'],'za')); open(S+'/y_x.cpp','w').write(pad(t,793))
a='01037248'; J=[]
F.update({'g':'  bool grow(u32 n, bool trim = false) {','y':'  u32 size() const {','s':'  void eos(u32 n) {'})
IA={'':lambda t:t,'q':lambda t:re.sub(r'\n  (int \w+\(|bool \w+\(|void inc|E peek|E operator|Ii_\w+& operator\+\+\(\)|int sgetc|int sbumpc|E\* g\w\(|static int ti\()',lambda m:'\n  '+(m.group(1).replace('static int','static '+AI+'int') if 'static' in m.group(1) else AI+m.group(1)),t).replace('static inline bool eqi','static inline '+AI+'bool eqi').replace('static inline int eof_','static inline '+AI+'int eof_')}
for v in 'jxkD':
 for ks in ('za','zagys'):
  for q in IA:
   t,sy=mk(a,'u16','01034b60','Bs<E>&',BB['0'],h=ai(DV[v],ks)); t=IA[q](t)
   for n in range(600,830,4): J.append((pad(t,n),v+ks+q+'_%d'%n))
r=go(a,sy,J,12)
