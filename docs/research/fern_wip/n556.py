import sys,re,itertools,collections; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n555 import *
import bat; from dual_c import comp
from concurrent.futures import ThreadPoolExecutor
def sig(L):
  o=[]
  for x in L:
    m=re.match(r'(stw|sth|stb|lhz) r\d+,(\d+)\(r1\)|addi r\d+,(r1),(\d+)$',x)
    if m:
      if m.group(3): o.append('a'+m.group(4))
      elif int(m.group(2))<140: o.append(m.group(1)[2]+m.group(2))
  return tuple(o)
def key(L): # slots of mk1(s1,w,s2) mk2(s1,w,s2) mc
  s=sig(L); st=[x[1:] for x in s if x[0]=='w' and x[1]!='c']; ad=[x[1:] for x in s if x[0]=='a' and int(x[1:])<116]; return '/'.join(st)+' '+'/'.join(ad)
T=key(bat.target(a))
def show(J,n=14):
  def f(i):
    try: return key(comp(sy,J[i][0],['-O2']))
    except Exception as e: return 'ERR'+str(e)[:150]
  with ThreadPoolExecutor(8) as ex: K=list(ex.map(f,range(len(J))))
  g=collections.OrderedDict()
  for k,j in zip(K,J): g.setdefault(k,[]).append(j[1])
  print('T',T)
  for k in sorted(g,key=lambda k:-len(g[k]))[:n]: print(len(g[k]),k,g[k][:3],'<<<' if k==T else '')
  return K
if __name__=='__main__': show(J)
