"""Unpack the drafts and scripts of this folder to where they ran (run from the repository root)."""
import os,re,glob,shutil
D=os.path.dirname(os.path.abspath(__file__))
os.makedirs('build/heron/uk',exist_ok=True); os.makedirs('/tmp/claude-0',exist_ok=True)
n=0
for f in glob.glob(D+'/drafts_*.txt'):
    p=re.split(r'^//==== (\w+)\n',open(f).read(),flags=re.M)
    for a,t in zip(p[1::2],p[2::2]):
        if not os.path.exists(q:=f'build/heron/uk/{a}.cpp'): open(q,'w').write(t); n+=1
for s,d in (('build_heron','build/heron'),('tmp','/tmp/claude-0')):
    for f in glob.glob(f'{D}/scripts/{s}/*'):
        q=d+'/'+os.path.basename(f)
        if not os.path.exists(q): shutil.copy(f,q)
print(n,'drafts restored')
