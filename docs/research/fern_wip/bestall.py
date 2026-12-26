# write the best auto.py source of each near miss to keep/au_ADDR.cpp and print its diff
import pickle,os,sys,subprocess,sweep
S=os.environ['S']; st=pickle.load(open(S+'/auto.pkl','rb'))
if len(sys.argv)<2:
    k=next(iter(st)); print(k,type(st[k]),str(st[k])[:300]); print(len(st)); sys.exit()
lo,hi=float(sys.argv[1]),float(sys.argv[2])
for a in sorted(st,key=lambda a:st[a]['pool'][0][0]):
    sc,src=st[a]['pool'][0]
    if not lo<=sc<=hi or os.path.exists(S+'/hkok/%s.cpp'%a): continue
    f=S+'/keep/au_%s.cpp'%a; open(f,'w').write(sweep.EX+src)
    d=subprocess.run(['sh',S+'/sd.sh',a,f],capture_output=True,text=True).stdout
    b=[l for l in src.splitlines() if l.strip() and not l.startswith(('#','extern "C" void stub','static inline int sc','__asm__'))]
    print('##',a,sc); print('\n'.join(x[:700] for x in b)); print(d[12:700])
