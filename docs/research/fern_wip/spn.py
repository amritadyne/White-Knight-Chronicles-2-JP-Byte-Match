"""spn(src, slots, flags): names and pseudo numbers of the variables spilled to given slots"""
import os,re,subprocess,tempfile,glob
S=os.environ['S']; R='/home/user/White-Knight-Chronicles-2-JP-Byte-Match'; G=glob.glob(R+'/tools/ppu-gcc/bin/*g++')[0]
def spn(src,slots,flags=['-O2']):
  d=tempfile.mkdtemp(dir=S); open(d+'/x.cpp','w').write(src)
  subprocess.run([G,*flags,'-S','-dlg','-I'+S+'/inc','-I'+R+'/include','x.cpp','-o','x.s'],cwd=d,capture_output=True)
  g=open(glob.glob(d+'/*.greg')[0]).read(); g=g[g.rindex(';; Function'):]; l=open(glob.glob(d+'/*.lreg')[0]).read(); l=l[l.rindex(';; Function'):]
  o=[]
  for s in slots:
    m=re.search(r'const_int %d \[[^\]]*\]\)\) \[\d+ (\S+)\+0'%s,g)
    n=m and m[1]; k=n and re.search(r'\(reg(?:/\w+)*:\w+ (\d+) \[ %s \]'%re.escape(n),l)
    o.append((s,n,k and int(k[1])))
  return o
