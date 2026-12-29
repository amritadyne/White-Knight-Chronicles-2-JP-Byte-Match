import subprocess,os,shutil
from multiprocessing.dummy import Pool
S=os.environ['S']; s0=open('build/try/pq.cpp').read(); D='const Dp* const d = ci->d.p;'
A='d->f[d->tb[sa->ty * 32 + sb->ty]].lc(*c.a, *c.b, t, f, (&c)->r2 != 0 ? &g : 0);'; assert D in s0 and A in s0
FN='__typeof__(&*d->f[0].lc) lf = d->f[d->tb[sa->ty * 32 + sb->ty]].lc; '
c1='lf(*c.a, *c.b, t, f, &g);'; c0='lf(*c.a, *c.b, t, f, 0);'
G='if (c.r2) new (&g) Fb(bg, c.cap2);'; assert G in s0
V={'two':s0.replace(A,FN+'if (c.r2) { %s } else { %s }'%(c1,c0)),
'two!':s0.replace(A,FN+'if (!c.r2) { %s } else { %s }'%(c0,c1)),
'fnfirst':s0.replace(D,'').replace(A,'if (c.r2) { %s } else { %s }'%(c1,c0)).replace(G,D+FN+G),
'fnfirstone':s0.replace(D,'').replace(A,'lf(*c.a, *c.b, t, f, c.r2 ? &g : 0);').replace(G,D+FN+G),
'full':s0.replace(A,'if (c.r2) %s else %s'%(A.replace('(&c)->r2 != 0 ? &g : 0','&g'),A.replace('(&c)->r2 != 0 ? &g : 0','0'))),
'pp':open('build/try/pp.cpp').read()}
def r(k):
  i=list(V).index(k); f='build/try/a5_%d.cpp'%i; open(f,'w').write(V[k]); d=S+'/zz_%d'%i; os.makedirs(d)
  o=subprocess.run('python3 $S/sbx.py 00fe06b8 _Z2jbPvP2Jb %s > %s/t2 2>&1; S=%s python3 $S/sbo.py q'%(f,d,d),shell=True,capture_output=True,text=True); 
  o=subprocess.run('sed "s#os.environ\\[.S.\\]#\'%s\'#" $S/sbo.py > %s/o.py; python3 %s/o.py q'%(d,d,d),shell=True,capture_output=True,text=True); os.remove(f); shutil.rmtree(d); return k,(o.stdout+o.stderr[-80:]).strip()
if __name__=='__main__':
  for x in Pool(4).map(r,V): print(x)
