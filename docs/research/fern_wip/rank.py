# scores every candidate file per address with the unit's flags; writes ADDR=FILE lists by flag, best first
import json,os,re,bat
S=os.environ['S']; B=json.load(open(S+'/best.json')); out={'-O2':[],'-O3':[]}
for a,fs in B.items():
    n=int(a,16); fl='-O2' if 0xac7000<=n<0xae8300 else '-O3'
    ss=[]
    for f in dict.fromkeys(fs):
        try: s=open(f).read()
        except OSError: continue
        s=re.sub(r'\n// as.*','',s); s=re.sub(r'^#include.*\n','',s,flags=re.M); ss.append((f,s))
    if not ss: continue
    try: r,_=bat.score(a,[s+'\n// as ._Z1f 0' for _,s in ss],fl=(['-O2','-fno-optimize-sibling-calls'] if 0xae0000<=n<0xae8300 else [fl]))
    except Exception as e: print(a,repr(e)[:80]); continue
    i=min(range(len(r)),key=lambda i:r[i]); out[fl].append((r[i],a,ss[i][0]))
for k in out:
    out[k].sort(); open(S+'/near%s.txt'%k,'w').write('\n'.join('%s=%s'%(a,f) for r,a,f in out[k] if r<120)); print(k,len(out[k]),[(r,a) for r,a,_ in out[k]][:80])
