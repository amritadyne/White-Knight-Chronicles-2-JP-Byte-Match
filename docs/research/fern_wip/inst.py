import sys,pickle,os
sys.path.insert(0,'/home/user/land/tools'); os.chdir('/home/user/land')
import lift, beam
S=os.environ['S']; F={}
import re
M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open(sys.argv[1]).read()))
for f in sys.argv[2:]:
    for a,v in pickle.load(open(f,'rb')).items():
        if a not in M or "keep" in f: F.setdefault(a,v)
print(len(F)); beam._install(F)
