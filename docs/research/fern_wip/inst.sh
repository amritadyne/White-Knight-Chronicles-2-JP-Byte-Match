# inst.sh ALL.pkl: install in /home/user/land what src/perm|game|hk don't have
cd /home/user/land; PYTHONPATH=tools python3 - $1 <<'E'
import pickle,re,subprocess,sys
g=pickle.load(open(sys.argv[1],'rb'))
d=subprocess.run(['grep','-rhoE',r'^\S.* fn_[0-9a-f]{8}\(.*\{','src/perm','src/game','src/hk'],capture_output=True,text=True).stdout
have={int(x,16) for x in re.findall(r'fn_([0-9a-f]{8})\(',d)}
new={a:x for a,x in g.items() if a not in have}; print(len(g),len(new)); pickle.dump(new,open('/tmp/inst.pkl','wb'))
E
python3 tools/beam.py --install /tmp/inst.pkl 2>&1 | tail -1
