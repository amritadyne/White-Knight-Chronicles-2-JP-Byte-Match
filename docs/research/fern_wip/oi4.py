import bat,re,os,itertools,pad
b=open('build/try/z8.cpp').read()
i=re.search(r'(?m)^static inline int cs\(.*\nstatic inline void push.*\n',b); L=[];I=[]
TT=['u32','int','X*','s64','u64']
for pt,ct,rt,ot in itertools.product(['u32','int','X*'],TT,TT,TT):
  cv=lambda t,x:'(%s)%s'%(t,x) if t in('u32','int','X*') else '(%s)(u32)%s'%(t,x)
  back=lambda t,x:'(%s)%s'%(ot,x) if t not in('s64','u64') and ot not in('s64','u64') or {t,ot}<={'s64','u64'} else ('(%s)(u32)%s'%(ot,x))
  for shape in range(2):
   for ord_ in range(2):
    c='static inline %s cs(volatile u32* p, %s o, u32 n) { '%(rt,pt)
    q='%s != %s'%((cv(ct,'r'),cv(ct,'o')) if ord_ else (cv(ct,'o'),cv(ct,'r')))
    if shape==0: c+='do { u32 r = __lwarx(p); if (%s) return %s; } while (!__stwcx(p, n)); return %s; }\n'%(q,cv(rt,'r'),cv(rt,'o'))
    else: c+='u32 r; do { r = __lwarx(p); if (%s) break; } while (!__stwcx(p, n)); return %s; }\n'%(q,cv(rt,'r'))
    for lo in ('u32','X*'):
     for w in range(2):
      A,B=back(rt,'cs(h, (%s)o, (u32)x)'%pt),cv(ot,'o')
      if w: A,B=B,A
      s=c+'static inline void push(volatile u32* h, X* x) { %s o; do { o = (%s)ld(h); x->nx = (X*)o; } while (unlikely(%s != %s)); }\n'%(lo,lo,A,B)
      L.append(b[:i.start()]+s+b[i.end():]); I.append(s)
print(len(L))
r,D=bat.score('00ad1628',L); seen={}
o=sorted(range(len(r)),key=lambda i:r[i]); print([(r[i],i) for i in o[:8]],r.count(999)); print(I[o[0]]); bat.show('00ad1628',D[o[0]],500)
if r[o[0]]==0: pad.solve('00ad1628',L[o[0]])
