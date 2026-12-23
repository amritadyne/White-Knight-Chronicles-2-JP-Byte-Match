import re,subprocess,sys,os,shutil
S=os.environ['S']; best={}
def show(p,lim=1300):
    a=re.search(r'([0-9a-f]{8})\w*\.cpp$',p)[1]
    r=subprocess.run(['python3','tools/try.py',p,'-d'],capture_output=True,text=True); t=r.stdout+r.stderr
    if best.get(a)==100: return
    if 'MATCH' in t[:80]:
        shutil.copy(p,f'{S}/dtok/{a}.cpp'); print('==',a,'MATCH'); best[a]=100; return
    if 'error' in t[:3000] and '%' not in t[:60]: print('==',a,t[:400]); return
    m=float(re.search(r'([\d.]+)%',t)[1]); 
    if m<=best.get(a,-1): return
    best[a]=m
    L=[l for l in t.split('\n')[1:] if l[:1] in '~!<>+-' and ' std ' not in l and ' ld ' not in l]
    f=lambda x: re.sub(r'\s+',' ',re.sub(r'#.*|<.*','',x)).strip()
    o=[]
    for l in L:
        x=f(l[10:52]); y=l[69:110]
        if x.startswith('bl ') and 'REL24' in y or 'TOC16' in y and '(r2)' in x: continue
        o.append(x+' | '+f(y))
    print('==',a,m); print('\n'.join(o)[:lim])
