# lpc.py: loop dump of the grouping loop: comp source -> (insns, moved lines)
import os,sys,subprocess,glob,re; S=os.environ['S']; R='/home/user/White-Knight-Chronicles-2-JP-Byte-Match'
G=sorted(glob.glob(R+'/tools/ppu-gcc/bin/*g++'))[0]
def lpc(src,nm='lp',lo=80,hi=125,fl=['-O2']):
  d=S+'/lpd/'+nm; os.makedirs(d,exist_ok=True)
  for f in glob.glob(d+'/*'): os.remove(f)
  open(d+'/a.cpp','w').write(src)
  subprocess.run([G,*fl,'-I'+R+'/include','-S','a.cpp','-o','a.s','-dL'],cwd=d,capture_output=True)
  t=open(glob.glob(d+'/a.cpp.*old-loop')[0]).read(); o=[]
  for m in re.finditer(r'Loop from (\d+) to \d+: (\d+) real insns\.\n(.*?)\n\n',t,re.S):
    if lo<=int(m.group(2))<=hi: o.append((int(m.group(2)),m.group(3).count('moved to')))
  return o
