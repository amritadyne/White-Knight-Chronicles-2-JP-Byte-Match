"""vwa.py SECS MAXRAW PERFN: vwt over best.txt"""
import sys,os,time; from vwt import *; import gmk; from ppfix import fix
E=time.time()+int(sys.argv[1]); mx=int(sys.argv[2]); pf=float(sys.argv[3])
rd=lambda p:set(l.split()[0] for l in open(p) if l.strip()) if os.path.exists(p) else set()
D=rd(S+'/vwa.done')|rd(S+'/qsyms.txt')|rd(S+'/m_now.txt')
L=[l.split() for l in open(S+'/best.txt') if len(l.split())>3]; L=sorted((x for x in L if x[0] not in D and int(x[1])<=mx),key=lambda x:int(x[1])); print(len(L),'to do',flush=True)
for x in L:
  if time.time()>E: break
  a=x[0]; open(S+'/vwa.done','a').write(a+'\n'); f=[p for p in (S+'/x9_%s.cpp'%a,S+'/best/%s.cpp'%a,S+'/'+x[2]) if os.path.exists(p)]
  gmk.FL[:]=x[3:]; c=[]
  for p in f[:2]:
    try: b=fix(open(p).read()); init(a,b); c.append((cnt(gmk.TG,O_(b)),b))
    except Exception: pass
  if not c: continue
  b=min(c,key=lambda z:z[0])[1]
  try: r0,best,n,k,ch=run(a,b,pf)
  except Exception as e: continue
  if best[0]<r0: s='%s %d -> %d %s'%(a,r0,best[0],[p[3] for p in best[1]]); print(s,flush=True); open(S+'/vwt_%s.cpp'%a,'w').write(app(b,best[1])); open(S+'/vwt.log','a').write(s+'\n')
