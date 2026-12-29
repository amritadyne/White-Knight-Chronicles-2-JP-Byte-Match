# ib.py min max secs [ADDR...] : constructors: hill-climb which members are set in the body (and in what order), plus member types
import sys
A=sys.argv; exec(open('build/heron/ty.py').read().split("out=open(LOG")[0].replace("LOG='/tmp/claude-0/ty.log'","LOG='/tmp/claude-0/ib.log'"))
def ctor(b):
  for m in re.finditer(r'\n(\w+)::\1\([^)]*\) (?:: )?',b):
    i=m.end(); colon=b[i-2:i]==': '; ini=[]; k=i
    if colon:
      while 1:
        q=re.match(r'\s*(\w+)\(',b[k:]); 
        if not q: break
        d=0;e=k+q.end()-1
        while 1:
          if b[e]=='(': d+=1
          if b[e]==')':
            d-=1
            if d==0: break
          e+=1
        ini.append((q[1],b[k+q.end():e])); k=e+1
        if b[k:k+1]==',': k+=1
        else: break
    o=b.index('{',k); return m.start(),i-(2 if colon else 0),o,ini
  return None
def body0(b,o):
  # leading simple assignments
  k=o+1; L=[]
  while 1:
    q=re.match(r'\s*(\w+) = ((?:-?[\w.]+(?:f)?|\(\w+\*?\)\w+));',b[k:])
    if not q: break
    L.append((q[1],q[2])); k+=q.end()
  return L,k
out=open(LOG,'a')
for ad in L:
  if ad in mt or ad in done or ad in seen: continue
  f=f'build/heron/uk/{ad}.cpp'
  try:
    s=open(f).read(); c0=re.search(r'\n(\w+)::\1\(',s)
    if not c0: continue
    base=sc(s)
    if not lo<=base<=hi: continue
    H,b,T=split(s); T=[t for t in T if t[0]<ctor(b)[0]]
    st,i,o,ini=ctor(b); lead,k=body0(b,o)
    mov=[(n,v) for n,v in ini if re.fullmatch(r'-?[\w.]+f?',v)]; fix=[x for x in ini if x not in mov]
    names=set(n for n,_ in mov)
    if len(mov)+len(lead)<2: out.write(f'{ad} {base} {base} few\n'); out.flush(); continue
    pre=b[:i]; post=b[k:]
    def mk(g):
      ty,body=g; bn=set(n for n,_ in body)
      L1=[x for x in ini if x[0] not in bn]
      head=pre+((': '+', '.join('%s(%s)'%x for x in L1)+' ') if L1 else '')+'{ '+' '.join('%s = %s;'%x for x in body)+' '+post
      return app(H,head,T,ty)
    first=base; best=(base,([t[2] for t in T],list(lead))); random.seed(ad); t0=time.time(); tried=set(); n=0
    allm=mov+[x for x in lead if x[0] not in names]
    while time.time()-t0<SEC and best[0]:
      C=[];m=0
      while len(C)<12 and m<200:
        m+=1; ty,bo=list(best[1][0]),list(best[1][1]); r=random.random()
        for _ in range(random.choice((1,1,2,3))):
          r=random.random()
          if r<.25 and T: j=random.randrange(len(T)); ty[j]=random.choice(DOM[T[j][2]])
          elif r<.5 and bo:
            x=bo.pop(random.randrange(len(bo)))
            if x[0] not in names or random.random()<.5: bo.insert(random.randrange(len(bo)+1),x)
          else:
            j=random.randrange(len(allm)); w=random.choice((1,1,2,3,5)); 
            for x in allm[j:j+w]:
              if x in bo: bo.remove(x)
            p=random.choice((len(bo),len(bo),0,random.randrange(len(bo)+1))); bo[p:p]=allm[j:j+w]
        key=(tuple(ty),tuple(bo))
        if key not in tried: tried.add(key); C.append((ty,bo))
      if not C: break
      with ThreadPoolExecutor(3) as ex:
        for r in zip(ex.map(lambda g:sc(mk(g)),C),C):
          n+=1
          if r[0]<=best[0]: best=r
    if best[0]<first: open(f,'w').write(mk(best[1]))
    if best[0]==0: subprocess.run(['bash','/tmp/claude-0/fx.sh',ad],stdout=subprocess.DEVNULL)
    out.write(f'{ad} {first} {best[0]} {n}\n'); out.flush()
  except Exception as e: out.write(f'{ad} err {str(e)[:60]!r}\n'); out.flush()
