# hill climb on order of statements inside KK() { ... } or a marked region: hc.py ADDR START END rounds
exec(open('/tmp/claude-0/ffv.py').read())
import sys,random,io,contextlib
ad,a,b,n=sys.argv[1:5]
def score(al):
  f=io.StringIO()
  with contextlib.redirect_stdout(f): Q(ad,'XX9',[('XX9',al)],show=1)
  return f.getvalue().split('\n')[0]
for r in range(int(n)):
  s=bd(ad); i=s.index(a)+len(a); j=s.index(b,i)
  st=[x.strip()+';' for x in s[i:j].split(';') if x.strip()]
  al=[s]
  for x in range(len(st)):
    for y in range(len(st)):
      if x!=y:
        q=st[:]; e=q.pop(x); q.insert(y,e); al.append(s[:i]+' '+' '.join(q)+' '+s[j:])
  for k in range(60):
    q=st[:]
    for _ in range(2):
      x=random.randrange(len(q)); e=q.pop(x); q.insert(random.randrange(len(q)+1),e)
    al.append(s[:i]+' '+' '.join(q)+' '+s[j:])
  o=score(al); print(o,flush=True)
  if '(0,)' in o or ' 0.0 ' in o: break
