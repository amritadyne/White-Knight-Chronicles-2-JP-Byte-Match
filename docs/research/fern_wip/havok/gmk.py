# generic variants: init(addr, text) ; rp ; ev(J) -> (normalised diffs, raw diffs, name)
import os,sys,re,difflib; S=os.environ['S']; import bat; from dual_c import comp
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
TG=NT=Y=None; FL=['-O2']
def nz(L): return [re.sub(r'\br(?!1\b)\d+','R',re.sub(r'-?\d+\(r1\)','S(r1)',re.sub(r'(addi r\d+,r1,)\d+',r'\1S',x.split('>')[0]))) for x in L]
def cnt(a,b): return sum(1 for l in difflib.unified_diff(a,b,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---'))
def init(a,t):
  global TG,NT,Y; TG=bat.target(a); NT=nz(TG); Y=re.findall(r'// as \.(\S+)',t)[-1]
def rp(*p):
  def f(t):
    for a,b in p:
      if a not in t: raise KeyError(a[:60])
      t=t.replace(a,b)
    return t
  return f
def ap(t,*fs):
  for f in fs: t=f(t)
  return t
def ev(J,out='w_gm',top=25):
  def one(j):
    try: O=comp(Y,j[0],FL)
    except Exception as e: return (99999,99999,j[1])
    if not O: return (99999,99999,j[1])
    return (cnt(NT,nz(O)),cnt(TG,O),j[1])
  with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
  o=sorted(range(len(J)),key=lambda k:R[k][:2]); g=defaultdict(list)
  for k in o: g[R[k][:2]].append(R[k][2])
  for q in list(g)[:top]: print(q,len(g[q]),[str(x)[:60] for x in g[q][:8]])
  open(S+'/%s.cpp'%out,'w').write(J[o[0]][0]); return R
def show(s,n=1,w=200):
  O=comp(Y,s,FL); o=nz(O)
  for g in difflib.SequenceMatcher(None,NT,o,False).get_opcodes():
    if g[0]!='equal': print(g[1],g[3],'-',' | '.join(TG[g[1]:g[2]])[:w],'\n      +',' | '.join(O[g[3]:g[4]])[:w])
def raw(s,n=1,m=120):
  for l in list(difflib.unified_diff(TG,comp(Y,s,FL),lineterm='',n=n))[2:m]: print(l)
def O_(s): return comp(Y,s,FL)
def T_(): return TG
