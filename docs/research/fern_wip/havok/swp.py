# greedy sweep of source-form changes over open drafts: swp.py LO HI [ADDR...] (range of the first score); best -> $S/sw/ADDR.cpp
import os,re,sys,glob,time,collections,random; S=os.environ['S']
from multiprocessing import Pool
import gmk
FL='-O3 -fno-strict-aliasing -fno-exceptions'.split()
def pre():
  C=collections.Counter()
  for f in glob.glob(S+'/hp/so_*.cpp')+glob.glob(S+'/keep/hj_*.cpp')+glob.glob(S+'/best/*.cpp'):
    for l in set(open(f,errors='ignore').read().split('\n')): C[l]+=1
  return {l for l,n in C.items() if n>=25}
PRE=None
def block(t,i):
  d=0
  for j in range(i,len(t)):
    if t[j]=='{': d+=1
    elif t[j]=='}':
      d-=1
      if d==0: return j+1
  return -1
def paren(t,i):
  d=0
  for j in range(i,len(t)):
    if t[j]=='(': d+=1
    elif t[j]==')':
      d-=1
      if d==0: return j+1
  return -1
def stm(t,i):
  while t[i:i+1]==' ': i+=1
  if t[i:i+1]=='{': return block(t,i)
  m=re.compile(r'(if|for|while|switch) \(').match(t,i)
  if m:
    j=paren(t,m.end()-1); k=stm(t,j)
    if m[1]=='if' and t[k:k+6]==' else ': k=stm(t,k+5)
    return k
  d=0
  for j in range(i,len(t)):
    if t[j] in '({[': d+=1
    elif t[j] in ')}]':
      d-=1
      if d<0: return -1
    elif t[j]==';' and d==0: return j+1
  return -1
MIR={'<':'>','>':'<','<=':'>=','>=':'<=','==':'==','!=':'!='}
TY={'int':['u32','long'],'u32':['int'],'bool':['hkBool','int'],'hkBool':['bool','int'],'u8':['bool','hkBool','s8'],'u16':['s16','u32'],'s16':['u16'],'long':['int'],'s8':['hkBool','u8'],'void':['int']}
OPD=r'(?:\*?[A-Za-z_][\w]*(?:(?:\.|->)\w+|\[[\w.]+\]|\(\))*|\d+)'
def muts(t):
  L=t.split('\n'); pos=0; out=[]
  for l in L:
    a=pos; pos+=len(l)+1
    if l in PRE or l.startswith(('#','//','/*')) or len(l)<12: continue
    def add(i,j,r,n): out.append((a+i,a+j,r,n))
    for m in re.finditer(r'\b(int|u32|bool|hkBool|u8|u16|s16|s8|long|void)\b(?=[ )&*;,])',l):
      if m[1]=='void' and not re.match(r' \w+\(',l[m.end():]): continue
      if l[max(0,m.start()-9):m.start()].endswith(('typedef ','unsigned ','struct ')): continue
      for r in TY[m[1]]: add(m.start(1),m.end(1),r,'ty')
    for m in re.finditer(r'(\w+\([^(){};]*\))( const)?( __asm__\("fn_\w+"\))?;',l):
      if re.search(r'\w[ *&]+$',l[:m.start()]) and not re.search(r'(return|else|new) $|= *$',l[:m.start()]) and (re.search(r'\bfn_|stub_',m[1]) or m[3]):
        e=m.end()-1; add(m.end(1)+len(m[2] or ''),m.end(1)+len(m[2] or ''),' throw()','thr'); add(e,e,' __attribute__((pure))','pure')
    for m in re.finditer(r'(?<![\w.>])('+OPD+r') (==|!=|<=|>=|<|>) ('+OPD+r')(?![\w.(\[]|->)',l):
      x,o,y=m[1],m[2],m[3]
      add(m.start(),m.end(),'%s %s %s'%(y,MIR[o],x),'mir')
      if not x[0].isdigit(): add(m.start(),m.end(),'({ __typeof__(%s) y_ = %s; y_; }) %s %s'%(x,x,o,y),'tmp')
      if not y[0].isdigit(): add(m.start(),m.end(),'%s %s ({ __typeof__(%s) y_ = %s; y_; })'%(x,o,y,y),'tmp')
      for c in ('(int)','(u32)','(long)'): add(m.start(),m.end(),'%s %s %s%s'%(x,o,c,y),'cast')
    for m in re.finditer(r'(?<![\w.>)])('+OPD+r') ([+*&|]) ('+OPD+r')(?![\w.(\[]|->)',l):
      add(m.start(),m.end(),'%s %s %s'%(m[3],m[2],m[1]),'com')
    for m in re.finditer(r'\bif \(',l):
      j=paren(l,m.end()-1)
      if j<0: continue
      c=l[m.end():j-1]; k=stm(l,j)
      if k<0: continue
      A=l[j:k].strip()
      if '&&' not in c and '||' not in c:
        n=c[1:] if re.fullmatch(r'!'+OPD,c) else '!(%s)'%c
        if l[k:k+6]==' else ':
          k2=stm(l,k+5)
          if k2>0: add(m.start(),k2,'if (%s) { %s } else { %s }'%(n,l[k+6:k2],A),'inv')
        elif re.search(r'(return|break|continue)[^;]*; *\}?$',A):
          q=k; ee=[]
          while q<len(l) and l[q:].strip() and l[q:].lstrip()[0]!='}':
            z=stm(l,q)
            if z<0: break
            q=z
          R=l[k:q].strip()
          if R:
            add(m.start(),q,'if (%s) { %s } else { %s }'%(c,A,R),'els'); add(m.start(),q,'if (%s) { %s } %s'%(n,R,A.strip('{} ')+(' ' if A[0]=='{' else '')),'inv')
      elif '||' not in c and c.count('&&')==1 and l[k:k+6]!=' else ':
        x,y=c.split(' && '); add(m.start(),j,'if (%s) if (%s)'%(x,y),'nest'); add(m.start(),j,'if (%s && %s)'%(y,x),'com')
      if re.fullmatch(OPD,c): add(m.end(),j-1,c+' != 0','nz'); add(m.end(),j-1,'(bool)'+c,'nz')
      if re.fullmatch('!'+OPD,c): add(m.end(),j-1,c[1:]+' == 0','nz')
    for m in re.finditer(r'\breturn ([^;{}]+);',l):
      e=m[1]
      if re.fullmatch(OPD,e): continue
      add(m.start(),m.end(),'{ __typeof__(%s) r_ = %s; return r_; }'%(e,e),'ret')
    for m in re.finditer(r'(?<=[{;}] )(?:const )?(?:[A-Za-z_]\w*)(?: const)?[ *&]+(\w+) = ([^;{}]+);',l):   # inline a local
      j=stm(l,m.start()); 
      if j!=m.end(): continue
      v=m[1]; e=m[2]
      # scope end
      d=0; q=len(l)
      for z in range(m.end(),len(l)):
        if l[z]=='{': d+=1
        elif l[z]=='}':
          d-=1
          if d<0: q=z; break
      R=l[m.end():q]
      if not re.search(r'\b%s\b *(=[^=]|\+\+|--|\+=|-=)|(\+\+|--)%s\b'%(v,v),R): add(m.start(),q,re.sub(r'(?<![.>\w])%s\b'%v,lambda _:'(%s)'%e if ' ' in e else e,R).strip()+' ','inl')
      if '*' not in l[m.start():m.start(1)] and '&' not in l[m.start():m.start(1)]:
        if l[m.start():].startswith('const '): add(m.start(),m.start()+6,'','cst')
    for m in re.finditer(r'\{ ',l):   # statement order
      i=m.end(); P=[]
      while i<len(l) and l[i:i+1]!='}':
        j=stm(l,i)
        if j<0: break
        P.append((i,j)); i=j
        while l[i:i+1]==' ': i+=1
      if len(P)<2 or len(P)>40: continue
      for x in range(len(P)-1):
        for y in (x+1,x+2,x+3):
          if y<len(P):
            s=l[P[x][0]:P[x][1]]; r=l[P[x+1][0]:P[y][1]]
            add(P[x][0],P[y][1],r+' '+s,'mv')
            if y>x+1: r=l[P[x][0]:P[y-1][1]]; s=l[P[y][0]:P[y][1]]; add(P[x][0],P[y][1],s+' '+r,'mv')
    for m in re.finditer(r'(?<=[(,] |.\()([a-z_]\w*)(?=[,)])',l):
      if l[m.start()-1:m.start()] in '( ': 
        for c in ('(u32)','(void*)','(int)'): add(m.start(),m.end(),c+m[1],'arg')
    for m in re.finditer(r'\((u32|int|void\*|long|u8|const \w+\*)\)(?=[\w(&])',l): add(m.start(),m.end(),'','unc')
    for m in re.finditer(r'\.d\[',l): add(m.start(),m.end(),'[','idx')
    for m in re.finditer(r'(?<=[ (])(\w+(?:\.\w+|->\w+)*)\[(\w+)\]',l): add(m.start(),m.end(),'(*(%s + %s))'%(m[1],m[2]),'idx')
    for m in re.finditer(r'\) const(?= [{;_])',l): add(m.start(),m.end(),')','mcs')
  return out
sc=lambda r:10*r[0]+r[1]
def one(t):
  try: O=gmk.comp(gmk.Y,t,FL)
  except Exception: return (99999,99999)
  if not O: return (99999,99999)
  return gmk.cnt(gmk.NT,gmk.nz(O)),gmk.cnt(gmk.TG,O)
def ap(t,x): return t[:x[0]]+x[2]+t[x[1]:]
def full(t): return t if 'wkc2.h' in t else '#include "wkc2.h"\n#include <altivec.h>\n'+t
def walk(a,B,t0,T):
  r0=r=B[0]; t=B[1]; gmk.init(a,t); b,bt=r,t; seen={t}; n=0; last=time.time()
  while sc(b) and time.time()-t0<T:
    M=muts(t); random.shuffle(M); ok=0
    for x in M[:80]:
      if time.time()-t0>T: break
      u=ap(t,x)
      if u in seen: continue
      seen.add(u); n+=1; q=one(u); d=sc(q)-sc(r)
      if d<=0 or random.random()<2.718**(-d/4.0)*0.3:
        t,r=u,q; ok=1
        if sc(q)<sc(b): b,bt=q,u; last=time.time(); open(S+'/sw/%s.cpp'%a,'w').write(bt)
        break
    if not ok or time.time()-last>25 or sc(r)>sc(b)+25: t,r=bt,b; last=time.time() if ok==0 or time.time()-last>25 else last
  return a,r0,b,'walk %d'%n
def go(j):
  a,fs,lo,hi,T=j; t0=time.time()
  try:
    B=None
    for f in fs:
      t=full(open(f,errors='ignore').read()); gmk.init(a,t); r=one(t)
      if B is None or sc(r)<sc(B[0]): B=(r,t,gmk.Y)
    if B is None or not lo<=sc(B[0])<=hi: return a,B and B[0],None,''
    if os.environ.get('WALK'): return walk(a,B,t0,T)
    r0=r=B[0]; t=B[1]; gmk.init(a,t); H=[]
    while sc(r) and time.time()-t0<T:
      M=muts(t); random.shuffle(M); im=[]
      seen=set()
      for x in M:
        if time.time()-t0>T: break
        u=ap(t,x)
        if u in seen: continue
        seen.add(u); q=one(u)
        if sc(q)<sc(r): im.append((sc(q),x))
        if sc(q)==0: break
      if not im: break
      im.sort(key=lambda z:z[0]); cur=im[0]; t2=ap(t,cur[1]); r2=one(t2); H.append(cur[1][3]); used=[cur[1]]
      for z in im[1:12]:
        x=z[1]
        if any(not(x[1]<=u[0] or x[0]>=u[1]) for u in used): continue
        u2=t
        for w in sorted(used+[x],key=lambda w:-w[0]): u2=ap(u2,w)
        q=one(u2)
        if sc(q)<sc(r2): t2,r2=u2,q; used.append(x); H.append(x[3])
      t,r=t2,r2
    if sc(r)<sc(r0): open(S+'/sw/%s.cpp'%a,'w').write(t)
    return a,r0,r,' '.join(H)
  except Exception as e: return a,None,None,'ERR '+repr(e)[:80]
if __name__=='__main__':
  lo,hi=int(sys.argv[1]),int(sys.argv[2]); A=sys.argv[3:]; os.makedirs(S+'/sw',exist_ok=True); PRE=pre()
  done={l.split()[0] for l in open('/home/user/land/build/check.log') if ' MATCH' in l}|{l.split()[0] for l in open(S+'/qsyms.txt')}
  F=collections.defaultdict(list)
  for d in ('sw','hp','best','keep','fsw'):
    for f in glob.glob(S+'/%s/*.cpp'%d):
      s=open(f,errors='ignore').read(); m=re.findall(r'// as \.(\S+) ([0-9a-f]{8})',s)
      if len(m)==1 and m[0][1] not in done and '00c80000'<=m[0][1]<'01016000' and len(s)<150000: F[m[0][1]].append(f)
  J=[(a,F[a][:8],lo,hi,float(os.environ.get('T','120'))) for a in sorted(F) if not A or a in A]
  print(len(J),'functions',flush=True); n=collections.Counter()
  with Pool(int(os.environ.get('J','3'))) as p:
    for a,r0,r,h in p.imap_unordered(go,J):
      if r and sc(r)==0: n['exact']+=1; print('EXACT',a,r0,h,flush=True)
      elif r and sc(r)<sc(r0): n['closer']+=1; print('closer',a,r0,r,h[:80],flush=True)
      elif r is None and h: n['err']+=1; print(a,h,flush=True)
      elif r: n['same']+=1
      else: n['out']+=1
  print(dict(n))
