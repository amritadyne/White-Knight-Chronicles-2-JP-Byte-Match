import pickle,os,sys,subprocess
r=pickle.load(open(os.environ['S']+'/vl.pkl1','rb')); a=int(sys.argv[1],16); v=r[a,sys.argv[2]]
p='build/try/ke/v_%08x.cpp'%a; open(p,'w').write(v[1]); print(v[1][-int(sys.argv[3]):] if len(sys.argv)>3 else '')
o=subprocess.run([sys.executable,'tools/try.py',p,'-d'],capture_output=True,text=True).stdout; print('\n'.join(l[:108] for l in o.split('\n') if l[:1]in'!~')[:2600])
