import subprocess,os,sys
S=os.environ['S']; B_=os.path.abspath('tools/ppu-gcc')+'/'
def dump(s,name='d',fl=['-O2']):
    d=S+'/dmp/'+name; os.makedirs(d,exist_ok=True)
    for f in os.listdir(d): os.remove(d+'/'+f)
    open(d+'/a.cpp','w').write(s)
    r=subprocess.run([B_+'bin/ppu-lv2-g++','-B'+B_+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B_+'bin/ppu-lv2-','-I'+os.path.abspath('include')]+fl+['-fdump-tree-all-vops','-c','-o','a.o','a.cpp'],capture_output=True,text=True,cwd=d); print(r.stderr[:200]); return d
