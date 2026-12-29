import subprocess,os
from multiprocessing.dummy import Pool
S=os.environ['S']; s0=open('build/try/pp.cpp').read(); a='__asm__ volatile ("");'; assert a in s0
V={k:s0.replace(a,a*k) for k in (1,2,3,4,5,6,8,10,12,16,20,30)}
V['c']=s0.replace('c.nh = (u16)f.n.p;',a+'c.nh = (u16)f.n.p;'); V['t']=s0.replace('new (&f)',a+'new (&f)'); V['e']=s0.replace('if (c.nh > 0)',a+'if (c.nh > 0)')
def r(k):
  f='build/try/a4_%s.cpp'%k; open(f,'w').write(V[k]); os.makedirs(S+'/zz_%s'%k,exist_ok=True)
  o=subprocess.run('python3 $S/sbx.py 00fe06b8 _Z2jbPvP2Jb %s > $S/zz_%s/t2 2>&1; sed "s#\'/t2\'#\'/zz_%s/t2\'#" $S/sbo.py > $S/zz_%s/o.py; python3 $S/zz_%s/o.py q; rm -r $S/zz_%s'%(f,k,k,k,k,k),shell=True,capture_output=True,text=True); os.remove(f); return k,(o.stdout+o.stderr[-80:]).strip()
for x in Pool(4).map(r,V): print(x)
