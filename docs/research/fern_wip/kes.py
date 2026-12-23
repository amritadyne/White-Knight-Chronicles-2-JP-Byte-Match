"""kes.py: scores of build/try/ke/ADDR.cpp for functions not matched in the baseline"""
import os,re,io,contextlib,glob,sys
import fam
m=set(re.findall(r'([0-9a-f]{8})\D{0,40}MATCH',open('/home/user/land/build/check_base26.log').read()))
m|={re.search(r'([0-9a-f]{8})\.cpp',f)[1] for f in glob.glob(os.environ['S']+'/hand/*.cpp')}
o=[]
for f in sorted(glob.glob('build/try/ke/0*.cpp')):
    a=re.search(r'([0-9a-f]{8})\.cpp',f)
    if not a or a[1] in m: continue
    b=io.StringIO()
    with contextlib.redirect_stdout(b): fam.sv(int(a[1],16),{'a':open(f).read()},1)
    g=re.search(r'\((\d+),',b.getvalue())
    if g: o.append((int(g[1]),a[1]))
for s,a in sorted(o): print(s,a)
