# aprm.py SECONDS FILE... : mark every run of simple assignments in the source and run prm.py on it; exact ones go to build/try/ti/done, better ones to build/menu/better
import sys,re,os,subprocess,shutil
sys.path[:0]=['tools/research/menu']; import vary
T='build/menu/ap/'; [os.makedirs(d,exist_ok=True) for d in (T,'build/menu/done','build/menu/better')]; lim=sys.argv[1]
LV=r'(?!return\b|typedef\b|struct\b|using\b)[^;{}=()"]*(?:\([^;{}=()"]*\)[^;{}=()"]*)*'
RUN=re.compile(r'(?<=[;{}] )(?:%s=(?!=)[^;{}"]*;[ ]?){2,}'%LV)
for f in sys.argv[2:]:
    a=os.path.basename(f)[:8]
    if os.path.exists('build/menu/done/%s.cpp'%a): continue
    s=open(f).read()
    try: s=vary.resolve(s) if '@{' in s else s
    except Exception: continue
    h=s.find('//BODY'); 
    def mk(m):
        st=[x for x in m[0].split(';') if x.strip()]
        return '/*<*/'+m[0]+'/*>*/' if all(not re.search(r'\w\(',x.split('=',1)[1]) for x in st) else m[0]
    m=s[:h]+RUN.sub(mk,s[h:])
    n=m.count('/*<*/')
    if not n: print(a,'no span'); continue
    p=T+a+'.cpp'; open(p,'w').write(m)
    if os.path.exists(p+'.best'): os.remove(p+'.best')
    r=subprocess.run(['python3','tools/research/menu/prm.py',p,lim],capture_output=True,text=True,stdin=subprocess.DEVNULL,env=dict(os.environ,J=os.environ.get('J','4'))).stdout.split('\n')
    st=[x for x in r if x.startswith('start')]; en=[x for x in r if x.startswith('end')]
    if not en: print(a,'fail'); continue
    b0=float(st[0].split()[-1]); b1=float(en[0].split()[-1]); print(a,n,b0,b1,flush=True)
    if b1<b0:
        t=re.sub(r'/\*[<>]\*/','',open(p+'.best').read())
        open(('build/menu/done/' if b1==0 else 'build/menu/better/')+a+'.cpp','w').write(t)
