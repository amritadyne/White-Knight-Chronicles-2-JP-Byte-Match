"near-misses whose only differences are reversed compares or commutative operands"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import bat; from dual_c import comp
for l in open(S+'/best.txt'):
  if l[:8]<'00a7a434': continue
  f=l.split()
  if len(f)<4 or not f[1].isdigit() or int(f[1])>12: continue
  a=f[0]
  try:
    t=open(S+'/best/%s.cpp'%a).read(); y=re.search(r'// as \.(\S+)',t).group(1); T=bat.target(a); O=comp(y,t,f[3:])
  except Exception as e: continue
  if len(T)!=len(O): continue
  d=[(x,y) for x,y in zip(T,O) if x!=y]; k=0
  for x,y in d:
    p,q=re.split(r'[ ,]+',x),re.split(r'[ ,]+',y)
    if p[0][:3] in('cmp','bge','ble','blt','bgt') or (p[0]==q[0] and sorted(p)==sorted(q)): k+=1
  if d and k==len(d): print(a,len(d),d[:2],flush=True)
