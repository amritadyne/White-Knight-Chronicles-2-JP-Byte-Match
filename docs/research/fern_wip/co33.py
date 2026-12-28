from co28 import *
import random,sys,time
random.seed(int(sys.argv[1])); END=time.time()+int(sys.argv[2])
LN={'0':LL[0],'1':LL[1],'2':LL[2],'3':LL[3],'4':'u32 n, m; for (;;) { n = %s + 1; c += n; if (n1 < n) @ m = Tr<E>::len(f2) + 1; if (n1 <= m) @ f1 += n; f2 += m; n1 -= n; }'%X_,
'5':'for (;;) { u32 n = %s + 1; c += n; if (n <= n1) { u32 m = Tr<E>::len(f2) + 1; if (m < n1) { f1 += n; f2 += m; n1 -= n; continue; } } @ }'%X_,
'6':'while (0 < n1) { u32 n = %s + 1; c += n; if (n1 < n) @ u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @ f1 += n; f2 += m; n1 -= n; }'%X_,
'7':'for (;;) { u32 n = %s + 1; u32 m; c += n; if (n1 < n || n1 <= (m = Tr<E>::len(f2) + 1)) @ f1 += n; f2 += m; n1 -= n; }'%X_,
'8':'u32 n; do { n = %s + 1; c += n; if (n1 < n) @ u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @ f1 += n; f2 += m; n1 -= n; } while (true);'%X_}
IFS={'0':'if (l2[-1] != 0) { s.assign(f2, l2); f2 = s.cstr(); }','1':'if (*(l2 - 1) != 0) { s = Bs<E>(); s.assign(f2, l2); f2 = s.cstr(); }','2':'if (l2[-1] == 0) ; else { s.assign(f2, l2); f2 = s.cstr(); }','3':'if (l2[-1] != 0) f2 = s.assign(f2, l2).cstr();'}
def gen():
  p=dict(a=random.choice('1111qsu5'),q=random.choice('abcgAB'),e=random.choice((0,1)),t=random.choice(('uiii','uiii','uiii','uiui','iuii','iiii','uiiu')),lo=random.choice('gggrbkja'),o=random.choice(('t','t','tk','','tc','tm','tl')),r=random.choice('JJJI0K'),d=random.choice((0,1)),ap=random.choice(list(AP)),xe=random.choice(list(XE)),ft=random.choice('000izyw'),ln=random.choice(list(LN)),f=random.choice('0003'))
  s=m24(p['a'],p['q'],'0',p['e'],p['t'],'g',o=p['o'],r=p['r'],d=p['d']) if p['ft']=='0' else None
  if s is None:
    TT_=m20(p['a'],p['q'],'0',p['e'],o=p['o'],lo='g',d=p['d'],ft=p['ft'],r=p['r'])
    s=TT_; t=p['t']
    s=s.replace('static inline u32 lxfrm(','static inline %s lxfrm('%TY[t[1]]).replace('u32 c = 0;','%s c = 0;'%TY[t[0]])
    j=s.rindex('Bs<E> fn_0104ebb4('); u=s[j:].replace('u32 c;','%s c;'%TY[t[2]]).replace('const u32& k = @','const %s& k = @'%TY[t[3]]); s=s[:j]+u.replace('const u32& k = ','const %s& k = '%TY[t[3]]).replace('u32 k = ','%s k = '%TY[t[3]])
  g=LPS['g'].split('@@')[0]; s=s.replace(g,LPS[p['lo']].split('@@')[0],1) if p['lo'] in 'gkja' else s
  s=s.replace(LL[0].replace('@',EX[p['e']][0]),LN[p['ln']].replace('@',EX[p['e']][0]))
  s=s.replace(IFS['0'],IFS[p['f']])
  s=s.replace(A0,AP[p['ap']]).replace(ER,XE[p['xe']])
  return s,p
if __name__=='__main__':
  best=(9999,); n=0; seen=set(); F=open(S+'/co33_%s.txt'%sys.argv[1],'w')
  while time.time()<END:
    try: s,p=gen()
    except Exception as e: continue
    if s in seen: continue
    seen.add(s); n+=1; m=ms(s)
    if m[0]>12 and m[2]>120: continue
    o=ordr(s); k=m[2]+m[0]*4
    print(k,m,o,p,file=F,flush=True)
    if k<best[0]: best=(k,); open(S+'/co33_%s.cpp'%sys.argv[1],'w').write(s)
  print('n',n,best,file=F)
