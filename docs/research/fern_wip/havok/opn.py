"""opn.py LO HI MAXSIZE [v]: open functions in the range, by size (v: only those using vector loads); prints addr size insns best-draft flag"""
import sys,os,glob,re,struct; S=os.environ['S']; lo,hi,mx=int(sys.argv[1],16),int(sys.argv[2],16),int(sys.argv[3])
M=set(re.findall(r'\b[0-9a-f]{8}\b',open(S+'/m_now.txt').read())); Q=set(re.findall(r'[0-9a-f]{8}',' '.join(os.listdir(S+'/qout'))+open(S+'/qsyms.txt').read()))
B=set(re.findall(r'[0-9a-f]{8}',' '.join(os.listdir(S+'/best'))))|set(re.findall(r'[0-9a-f]{8}',open(S+'/best.txt').read()))
from classgen import *
o=Original(); R=[]
for l in open('config/functions.txt'):
  p=l.split('#')[0].split()
  if len(p)<2: continue
  try: a,n=int(p[0],16),int(p[1],16)
  except ValueError: continue
  h='%08x'%a
  if not(lo<=a<hi) or n>mx or h in M or h in Q: continue
  c=o.read(a,n); w=struct.unpack('>%dI'%(n//4),c); vec=sum(1 for x in w if x>>26==4 or (x>>26==31 and (x>>1&0x3ff) in(103,231))); calls=sum(1 for x in w if x>>26==18 and x&1); back=sum(1 for x in w if x>>26==16 and x&0x8000)
  if len(sys.argv)>4 and sys.argv[4]=='v' and not vec: continue
  R.append((n,h,vec,calls,back,'D' if h in B else '-'))
for r in sorted(R): print('%x %s v%d c%d l%d %s'%r)
