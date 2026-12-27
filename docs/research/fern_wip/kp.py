# kp.py ADDR...: verify $S/pt_ADDR.cpp with try.py; 100 % -> hkok, otherwise keep/ gets the better source
import os,sys,subprocess,bat,shutil; S=os.environ['S']; FL=os.environ.get('FL','-O3 -fno-strict-aliasing -fno-exceptions')
def keep(a,src):
    f='build/try/kp_%s.cpp'%a; open(f,'w').write('// flags: %s\n'%FL+bat.PRE+src)
    o=subprocess.run([sys.executable,'tools/try.py',f]+FL.split(),capture_output=True,text=True).stdout
    if 'MATCH' in o: shutil.copy(f,S+('/hkok/%s.cpp' if 'no-strict' in FL else '/gm/o3_%s.cpp' if '-O3' in FL else '/gm/u2_%s.cpp')%a); print('KEPT',a,flush=True)
    os.remove(f); return 'MATCH' in o
if __name__=='__main__':
    for a in sys.argv[1:]:
        s=open(S+'/pt_%s.cpp'%a).read()
        if not keep(a,s): open(S+'/keep/hj_%s.cpp'%a,'w').write(s)
