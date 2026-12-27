# sibk.py FROM TO...: copy a matched hkok source to a twin address, verify
import sys,os,re,subprocess,shutil; S=os.environ['S']; FL=os.environ.get('FL','').split()
a=sys.argv[1]; t=open(S+'/hkok/%s.cpp'%a).read()
for b in sys.argv[2:]:
    f='build/try/sk_%s.cpp'%b; open(f,'w').write(t.replace(a,b)); o=subprocess.run([sys.executable,'tools/try.py',f]+FL,capture_output=True,text=True); print(b,(o.stdout+o.stderr).strip().split('\n')[-1][:200])
    if 'MATCH' in o.stdout: shutil.copy(f,S+'/hkok/%s.cpp'%b)
    os.remove(f)
