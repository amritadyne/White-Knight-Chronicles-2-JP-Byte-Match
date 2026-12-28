"""names each side of every comparison and commutative operation: nmb.py SECS K/N [ADDR=FILE:FLAGS ...] (default: best.txt up to MAX, 12)
hits and improvements: $S/nb_ADDR.cpp"""
import os,re,sys,time; S=os.environ['S']; sys.path.insert(0,S)
from kp import run
import io,contextlib
PR={'||':1,'&&':2,'|':3,'^':4,'&':5,'==':6,'!=':6,'<':7,'>':7,'<=':7,'>=':7,'<<':8,'>>':8,'+':9,'-':9,'*':10,'/':10,'%':10}
TK=re.compile(r'\s+|//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[A-Za-z_]\w*|\d[\w.]*|->|\+\+|--|<<=|>>=|[-+*/%&|^=!<>]=|&&|\|\||<<|>>|.',re.S)
def toks(t):
  return [(m.start(),m.group()) for m in TK.finditer(t) if not m.group().isspace() and not m.group().startswith(('//','/*'))]
def ops(t,b,e):
  k=[x for x in toks(t) if b<=x[0]<e]; o=[]
  for i,(p,s) in enumerate(k):
    if s not in PR or s in ('||','&&','/','%','<<','>>') or i==0: continue
    q=k[i-1][1]
    if not (re.match(r'[\w)\]\'"]',q)) or q in('return','case'): continue
    if s=='*' and (re.match(r'(const|u?int|char|void|float|u8|u16|u32|s\d+)$',q)): continue
    pr=PR[s]; d=0; j=i-1
    while j>=0:
      x=k[j][1]
      if x in ')]': d+=1
      elif x in '([':
        if d==0: break
        d-=1
      elif d==0 and (x in ';{},?:' or x.endswith('=') and x not in('==','!=','<=','>=') or x in('return','if','while','else') or (x in PR and PR[x]<pr and j>0 and re.match(r'[\w)\]]',k[j-1][1]) and k[j-1][1]!='return')): break
      j-=1
    l=j+1; d=0; j=i+1
    while j<len(k):
      x=k[j][1]
      if x in '([': d+=1
      elif x in ')]':
        if d==0: break
        d-=1
      elif d==0 and (x in ';{},?:' or (x in PR and PR[x]<=pr and j>i+1 and re.match(r'[\w)\]\'"]',k[j-1][1]))): break
      j+=1
    if l>=i or j<=i+1: continue
    A=t[k[l][0]:p].strip(); r=k[j-1]; B=t[p+len(s):r[0]+len(r[1])].strip()
    if A and B: o.append((k[l][0],r[0]+len(r[1]),A,s,B))
  return o
RV={'<':'>','>':'<','<=':'>=','>=':'<=','==':'==','!=':'!=','+':'+','|':'|','&':'&','^':'^','*':'*'}
T_=lambda x:'__typeof__(%s)'%x
def forms(A,s,B):
  a='%s a_ = %s; '%(T_('('+A+')+0'),A); b='%s b_ = %s; '%(T_('('+B+')+0'),B); r=RV.get(s)
  o=['({ %s%sa_ %s b_; })'%(a,b,s),'({ %s%sa_ %s b_; })'%(b,a,s),'({ %sa_ %s (%s); })'%(a,s,B),'({ %s(%s) %s b_; })'%(b,A,s),'({ const %s& a_ = %s; a_ %s (%s); })'%(T_('('+A+')+0'),A,s,B),'({ const %s& b_ = %s; (%s) %s b_; })'%(T_('('+B+')+0'),B,A,s),
     '((%s) %s (__typeof__((%s)+0))(%s))'%(A,s,B,B),'((__typeof__((%s)+0))(%s) %s (%s))'%(A,A,s,B)]
  if r: o+=['((%s) %s (%s))'%(B,r,A),'({ %s%sb_ %s a_; })'%(a,b,r),'({ %s%sb_ %s a_; })'%(b,a,r),'({ %sb_ %s (%s); })'%(b,r,A),'({ %s(%s) %s a_; })'%(a,B,r)]
  if s in('==','!='): o+=['(((%s) ^ (%s)) %s 0)'%(A,B,s),'(((%s) - (%s)) %s 0)'%(A,B,s)]
  if s=='<': o+=['!((%s) >= (%s))'%(A,B)]
  if s in('<=','>=','<','>'): o+=['(((%s) - (%s)) %s 0)'%(A,B,s)] if 0 else []
  if s=='+': o+=['((%s) - -(%s))'%(A,B)]
  if s=='-': o+=['((%s) + -(%s))'%(A,B),'(-(%s) + (%s))'%(B,A)]
  return o
def go(a,t,fl,y=None,cut=400):
  m=re.search(r"// as \.(\S+)",t); y=y or os.environ.get("SYM") or m.group(1); e=m.start() if m else len(t); b=max([x.start() for x in re.finditer(r'\n\S[^\n]*\)\s*(const )?\{',t[:e])] or [0])
  if os.environ.get('START'): b=t.index(os.environ['START'])
  y=os.environ.get('SYM') or y
  J=[(t,'0')]
  for l,r,A,s,B in ops(t,b,e):
    for i,f in enumerate(forms(A,s,B)): J.append((t[:l]+f+t[r:],'%d/%s%s%s'%(i,A[:16],s,B[:16])))
  J=J[:cut]
  with contextlib.redirect_stdout(io.StringIO()): r=run(a,y,J,fl)
  z=[x for x in r if x[1]=='0'] or [(9999,)]
  if r[0][0]<z[0][0]:
    print(a,z[0][0],'->',r[0][0],r[0][1],len(J),flush=True); open(S+'/nb_%s.cpp'%a,'w').write(J[r[0][2]][0])
  return r[0][0],J[r[0][2]][0]
if __name__=='__main__':
  end=time.time()+float(sys.argv[1]); k,n=map(int,sys.argv[2].split('/')); L=[]
  if len(sys.argv)>3:
    for x in sys.argv[3:]: a,f=x.split('='); f,fl=f.split(':'); L.append((a,open(f).read(),fl.split()))
  else:
    mx=int(os.environ.get('MAX','12'))
    for l in open(os.environ.get('LST',S+'/best.txt')):
      f=l.split()
      if len(f)>3 and f[1].isdigit() and int(f[1])<=mx: L.append((f[0],None,f[3:]))
  c=0
  for a,t,fl in L[k::n]:
    if time.time()>end: break
    try:
      t=t or open(S+'/best/%s.cpp'%a).read(); s,t2=go(a,t,fl); c+=1
      if 0<s and t2!=t: go(a,t2,fl)
    except Exception as e: print(a,'ERR',str(e)[:80],flush=True)
  print('done',c)
