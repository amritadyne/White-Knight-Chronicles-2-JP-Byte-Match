# helpers: g(addr) finds the latest F( line for addr in any body; rep(); opt(x, key, list) replaces an option list
import re,os,glob
S=os.environ['S']
B=sorted((f for f in glob.glob(S+'/m*.body') if re.search(r'/m\d+\.body$',f)),key=lambda f:-int(re.search(r'm(\d+)\.body',f).group(1)))
CUR=os.environ.get('CUR','')
def g(a,i=0):
    for f in B:
        if CUR and f.endswith('/'+CUR+'.body'): continue
        m=[m.group(0).split(' if 0 else ')[-1] for m in re.finditer(r"^F\('%s'.*$"%a,open(f).read(),re.M)]
        m=[x for x in m if x.startswith('F(')]
        if m: return m[min(i,len(m)-1)]
    raise SystemExit('no '+a)
def rep(x,*prs):
    for p,q in prs:
        if p not in x: print('print("NOPE %s")'%p[:40].replace('"',"'"))
        x=x.replace(p,q)
    return x
def opt(x,k,v):
    i=x.rfind(','+k+'=['); 
    if i<0: return x[:-1]+','+k+'='+repr(v)+')'
    d=0; j=i+len(k)+2; s=None
    while True:
        c=x[j]
        if s:
            if c=='\\': j+=1
            elif c==s: s=None
        elif c in '\'"': s=c
        elif c=='[': d+=1
        elif c==']':
            d-=1
            if d==0: break
        j+=1
    # comprehension etc: value may continue with '+[' ; cut only this literal
    return x[:i]+','+k+'='+repr(v)+x[j+1:]
_opt0=opt
def opt(x,k,v):
    import re
    x=re.sub(r",%s=[A-Za-z_][A-Za-z0-9_]*(\[[^\]]*\])?(?=[,)])"%re.escape(k),",%s=[]"%k,x)
    return _opt0(x,k,v)
