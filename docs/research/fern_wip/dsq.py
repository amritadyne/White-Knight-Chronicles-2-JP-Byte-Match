"dsq.py ADDR FILE FLAGS EXPR [REGEX]: inserts n dead statements { int k_ = EXPR; k_++; } at every statement boundary from the line matching REGEX (default: the last function) to the end"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run
def go(a,t,fl,ex,rx=None,ns=(1,2,3,4,5,6,8),top=6,forms=None):
  y=re.search(r'// as \.(\S+)',t).group(1); e=t.index('// as '); b=t.rindex('\n}\n',0,e); 
  if rx: i=re.search(rx,t).start()
  else: i=max(m.start() for m in re.finditer(r'\n\S[^\n]*\{',t[:b]))+1
  sp=[]; d=0; j=i
  while j<e:
    c=t[j]
    if c=='(': d+=1
    elif c==')': d-=1
    elif d==0 and c in ';{}':
      r=t[j+1:].lstrip()
      if t[j]=='{' and re.search(r'(=|struct \w+|union)\s*$',t[i:j]): pass
      elif not r.startswith(('else','//','struct','static','typedef','Ii_','};','extern')) and re.search(r'\{',t[i:j+1]): sp.append(j+1)
    j+=1
  J=[(t,'0')]
  for s in sp:
    for n in ns:
      for fk,f in enumerate(forms or ('{ int k_ = %s; k_++; }'%ex,)): J.append((t[:s]+' '+(f+' ')*n+t[s:],'%d@%d/%d'%(n,s-i,fk)))
  r=run(a,y,J,fl); print(len(sp),r[:top],r[-1][1][:100]); return r,J
if __name__=='__main__':
  a,f,fl,ex=sys.argv[1:5]; r,J=go(a,open(f).read(),fl.split(),ex,sys.argv[5] if len(sys.argv)>5 else None)
  open(S+'/dq_%s.cpp'%a,'w').write(J[r[0][2]][0])
