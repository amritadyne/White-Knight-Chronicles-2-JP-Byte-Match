import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n863 import *
import subprocess,glob
gp=glob.glob('tools/ppu-gcc/bin/*g++')[0]
def tid(t):
  open(S+'/tdir/q.cpp','w').write(t)
  s=subprocess.run([gp,'-O2','-maltivec','-mabi=altivec','-Iinclude','-S',S+'/tdir/q.cpp','-o','-'],capture_output=True,text=True).stdout
  i=s.index('._ZNK11Np_010403084fput'); s=s[i:]; L=[l for l in s.split('\n') if l.startswith('\t') and not l.startswith('\t.')]
  return [(i,l.split()[1][:22]) for i,l in enumerate(L) if l.startswith('\tbl') and ('fn_010579a4' in l or 'tidy' in l)],len(L)
if __name__=='__main__':
  for k,o,n in (('J',J0,1),('J',J0,29),('J',J0,60),('J',J0,300),('3',J0+'#define XS_TDW 3\n',1),('F3',J0.replace('FILLG 1','FILLG 3')+'#define XS_TDW 1\n',0),('T',J0.replace('#define XS_DTJ\n',''),0),('K',J0.replace('XS_DTJ','XS_DTK'),0),('D',J0.replace('XS_DTJ','XS_DTD'),0)):
    print(k,n,tid(fp(o,n,V['psg'])))
