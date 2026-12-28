# sco.py FILE REGEX [passes]: insns of the block holding REGEX, per pass
import glob,re,sys,os,subprocess,tempfile; S=os.environ['S']; R='/home/user/White-Knight-Chronicles-2-JP-Byte-Match'
G=sorted(glob.glob(R+'/tools/ppu-gcc/bin/*g++'))[0]; d=tempfile.mkdtemp(dir=S)
open(d+'/x.cpp','w').write(open(sys.argv[1]).read()); subprocess.run([G,'-O2','-I'+R+'/include','-S','x.cpp','-o','x.s','-da'],cwd=d,capture_output=True)
for p in (sys.argv[3].split(',') if len(sys.argv)>3 else ('life2','sched1','greg','sched2')):
  f=[x for x in glob.glob(d+'/x.cpp.*') if x.endswith('.'+p)][0]; t=open(f).read(); t=t[t.rindex(';; Function'):]
  I=re.split(r'\n(?=\((?:insn|call_insn|jump_insn|note|code_label|barrier))',t); I=[x for x in I if x.startswith('(')]
  k=[i for i,x in enumerate(I) if x.startswith('(call_insn')]
  c=[i for i,x in enumerate(I) if x.startswith('(insn') and re.search(sys.argv[2],x)][0]
  a=max(i for i in k if i<c); b=min(i for i in k if i>c); print('==',p)
  for x in I[a+1:b+1]:
    if x.startswith(('(note','(code_label','(barrier')): continue
    x=re.sub(r'\s+',' ',x); print(re.match(r'\((\w+)\S* (\d+)',x)[2], re.sub(r'\{.*?\}','',x[x.index('(',3):])[:170])
print(d)
