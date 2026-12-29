import zz3; from zz3 import *
src=open(S+'/zz4.py').read(); B=src[src.index("go('00dfea98','''")+17:]; B=B[:B.index("''')")]
i=B.index('struct Mo_'); j=B.index('void fn_00dfec18')
import sys; N1=[int(sys.argv[1])] if len(sys.argv)>1 else range(7); N2=[int(sys.argv[2])] if len(sys.argv)>1 else range(7); r=[]
for n1 in N1:
 for n2 in N2:
  for vt in ('virtual ~%s();','virtual ~%s() {}'):
   d=''
   def chain(p,n,last):
     s='';prev='Rt_00dfea98'
     for k in range(n):
       c='%s%d_00dfea98'%(p,k); s+='struct %s : %s { %s(hkFinishLoadedObjectFlag f) : %s(f) {} %s };\n'%(c,prev,c,prev,vt%c); prev=c
     s+='struct %s : %s { %s(hkFinishLoadedObjectFlag f) : %s(f) {} virtual ~%s(); };\n'%(last,prev,last,prev,last); return s
   d='struct Rt_00dfea98 { Rt_00dfea98(hkFinishLoadedObjectFlag f) {} virtual ~Rt_00dfea98()%s char x[284]; };\n'%(';' if '{' not in vt else ' {}')
   d+=chain('A',n1,'Kf_00dfea98')+chain('B',n2,'Mk_00dfea98')
   f='build/try/hkr_00dfea98.cpp'; open(f,'w').write(H.replace('stub_','stub_00dfea98_')+B[:i]+d+B[j:]+'// as ._Z41__static_initialization_and_destruction_0ii 00dfea98\n')
   o=subprocess.run(['python3','tools/try.py',f]+F,capture_output=True,text=True).stdout.split('\n')[0]; r.append((float(o.split()[1][:-1]) if '%' in o else 0,n1,n2,vt))
   if 'MATCH' in o: print(r[-1]); raise SystemExit
r.sort(); print(r[-4:])
