import re,glob,sys,collections,json; sys.path.insert(0,'tools/research/menu'); from loops import bal
H=collections.defaultdict(collections.Counter)
def args(s,i):
    e=bal(s,i); d=0; n=0; t=s[i+1:e].strip()
    if not t: return 0,e
    for c in t: d+=(c in '([{')-(c in ')]}'); n+=(c==',' and d==0)
    return n+1,e
G=collections.defaultdict(collections.Counter)
if __name__=='__main__':
    for f in glob.glob('build/menu/src/*.cpp'):
        s=open(f).read(); 
        if 'fn_@A(' not in s: continue
        s=s[s.index('fn_@A('):]
        for m in re.finditer(r'\b(fn_\w{8})\(',s): H[m[1]][args(s,m.end()-1)[0]]+=1
    for f in glob.glob('src/game/*.cpp'):
        s=open(f).read()
        for m in re.finditer(r'(?<=[;{}] )(?:[\w:*&]+ )+\*?(fn_\w{8})\(([^;{}]*?)\);',s):
            G[m[1]][args('('+m[2]+')',0)[0]]+=1
    out={}
    for k,c in H.items():
        if len(c)>1: 
            print(k,dict(c),'hand',dict(G.get(k,{})))
    VA={'fn_00bc3120','fn_00bc8890','fn_00bc36f0','fn_003c9788','fn_00034a8c'}
    N={}
    for k,c in H.items():
        if len(c)<2 or k in VA: continue
        tot=sum(c.values()); ok=[n for n,q in c.items() if n and (q/tot>=.1 or n in G.get(k,{}))]
        if ok: N[k]=min(ok)
    json.dump(N,open('tools/research/menu/argc.json','w'),indent=0); print(len(N))
