"""families of unmatched functions with the same code but for addresses and offsets: fams.py LO HI [MINBYTES]"""
import sys,struct,re; sys.path.insert(0,'tools')
from common import Original, load_functions
from collections import defaultdict
S='/tmp/claude-0/s/551377546439/scratchpad'; LO,HI=[int(x,16) for x in sys.argv[1:3]]
done=set(open(S+'/m_new.txt').read().split())|{l.split()[0] for l in open(S+'/qsyms.txt')}
o=Original(); F=load_functions()
def code(a,n):
  try: b=o.read(a,n)
  except Exception: b=o.bytes(a,n)
  return struct.unpack('>%dI'%(n//4),b[:n//4*4])
def nk(ws,loose):
  r=[]
  for w in ws:
    op=w>>26
    if op==18: r.append(w&0xfc000001)
    elif op==16: r.append(w&0xffff0000|(w&0xfffc if not loose else 0))
    elif op in(14,15,32,33,34,35,36,37,38,40,42,44,46,48,50,52,54,58,62) : r.append((w&0xffff0000) if loose or (w>>16&31)==2 or op in(14,15) and (w>>16&31)==13 else w)
    else: r.append(w)
  return tuple(r)
G=defaultdict(list); L=defaultdict(list)
it=F.items() if isinstance(F,dict) else F
for x in it:
  a,n=(x[0],x[1]) if not isinstance(x[1],(tuple,list)) else (x[0],x[1][0])
  if isinstance(a,str): a=int(a,16)
  if not isinstance(n,int): n=getattr(n,'size',0)
  if not LO<=a<HI or n<24: continue
  w=code(a,n); G[nk(w,0)].append((a,n)); L[nk(w,1)].append((a,n))
for nm,D in(('strict',G),('loose',L)):
  R=[]
  for k,v in D.items():
    u=[x for x in v if '%08x'%x[0] not in done]
    if len(u)<1 or len(v)<2: continue
    R.append((sum(x[1] for x in u),len(u),len(v)-len(u),v[0][1],['%08x'%x[0] for x in u]))
  R.sort(reverse=True); print(nm,len(R),sum(r[0] for r in R),'with a matched member:',sum(1 for r in R if r[2]),sum(r[0] for r in R if r[2]))
  for r in R[:int(sys.argv[3]) if len(sys.argv)>3 else 30]: print(r[0],'n%d'%r[1],'m%d'%r[2],r[3],' '.join(r[4][:5]))
