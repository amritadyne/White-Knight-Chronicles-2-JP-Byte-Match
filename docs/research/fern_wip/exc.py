"""exc.py: climb over declaration order, operand order and inlined/named temporaries of a branch-free expression function.
exc(addr, pre, post, [(name, expr)...], final, secs, seed, out); in expr {x|y|z OP} is written as {a OP b} with one-char OP & | + ; braces may nest."""
from hv1 import *; import random,re,time
def ren(e,sw):
  tab=[]
  def f(m):
    x=m.group(1); d=0
    for j,c in enumerate(x):
      if c=='(': d+=1
      elif c==')': d-=1
      elif d==0 and c in '&|+' and x[j-1]==' ' and x[j+1]==' ': break
    else: raise SystemExit('bad '+x)
    a,o,b=x[:j].strip(),c,x[j+1:].strip(); k=len(tab)
    tab.append('(%s %s %s)'%((b,o,a) if sw.get(k) else (a,o,b))); return '\x01%d\x02'%k
  while '{' in e: e=re.sub(r'\{([^{}]*)\}',f,e)
  while '\x01' in e: e=re.sub('\x01(\\d+)\x02',lambda m:tab[int(m.group(1))],e)
  return e,len(tab)
def exc(addr,pre,post,sts,final,secs=100,seed=1,out='hp/exc',ty='const int'):
  random.seed(seed); init(addr,pre+'int f(){}'+post); names=[n for n,_ in sts]; ex=dict(sts); ex['']=final
  def mk(st):
    order,sw,inl=st; m={}
    def tx(n):
      t=ren(ex[n],{i:1 for (q,i) in sw if q==n})[0]
      for z in names:
        if z in inl: t=re.sub(r'\b%s\b'%z,lambda _:'('+tx(z)+')',t)
      return t
    return pre+' '.join('%s %s = %s;'%(ty,n,tx(n)) for n in order if n not in inl)+' '+tx('')+post
  dep={n:set(z for z in names if re.search(r'\b%s\b'%z,ex[n])) for n in names}
  cnt={n:ren(ex[n],{})[1] for n in names+['']}
  uses={n:sum(len(re.findall(r'\b%s\b'%n,ex[q])) for q in names+['']) for n in names}
  alls=[(n,i) for n in cnt for i in range(cnt[n])]
  def ok(o):
    s=set()
    for n in o:
      if not dep[n]<=s: return 0
      s.add(n)
    return 1
  cur=(tuple(names),frozenset(),frozenset()); r=ev([(mk(cur),cur)],out=out,top=0); sc=(r[0][1],r[0][0]); best=(sc,cur); print('start',sc); t0=time.time(); seen={cur}
  while time.time()-t0<secs and best[0][0]>0:
    J=[]
    for _ in range(400):
      o,sw,inl=cur
      for _ in range(random.choice((1,1,2,3,5))):
        x=random.random()
        if x<.45:
          q=list(o); i=random.randrange(len(q)); v=q.pop(i); q.insert(random.randrange(len(q)+1),v)
          if ok(q): o=tuple(q)
        elif x<.85 and alls: sw=sw^{random.choice(alls)}
        else:
          c=[n for n in names if uses[n]==1]
          if c: inl=inl^{random.choice(c)}
      st=(o,sw,inl)
      if st not in seen: seen.add(st); J.append((mk(st),st))
      if len(J)>=60: break
    if not J: break
    R=ev(J,out='hp/tmp_exc_%s_%d'%(addr,seed),top=0); R=sorted(((x[1],x[0]),i) for i,x in enumerate(R)); s,i=R[0]
    if s<=sc or random.random()<.03: cur,sc=J[i][1],s
    if s<best[0]: best=(s,J[i][1]); print(s,len(seen)); open(S+'/'+out+'.cpp','w').write(J[i][0])
    if random.random()<.05: cur,sc=best[1],best[0]
  print('end',best[0],len(seen)); return mk(best[1])
