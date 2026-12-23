import pickle,sys; sys.path.insert(0,'tools'); from common import *
T,R,_=pickle.load(open(f'/tmp/claude-0/s/551377546439/scratchpad/lib_{sys.argv[1]}.pkl','rb'))
for n,r in R.items():
    if not isinstance(r,str): print(n,' '.join(f'{f[1:]}:{z}' for f,s,a,z in sorted(Object(r).functions(),key=lambda x:(x[1],x[2]))))
