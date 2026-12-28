"""adr.py OUTDIR FILE...: a pointer to a table initialised with &table[0] instead of table (GCC 4.1 then loads the address again in the loop's preheader), with and without -fno-gcse."""
import sys,os,re,multiprocessing as mp
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'tools','tools/research','tools/research/menu']
import vary
def one(a):
    out,f=a
    try:
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]; b=None
        fl=re.search(r'// flags: (.*)',s).group(1)
        arr=[g for g in set(re.findall(r'\b(g_(?:@A|\w{8})_\d+)\[\]',s))]
        T=[s]
        for g in arr:
            t=re.sub(r'(=\s*|\?\s*|:\s*)%s(\s*[;,:)+])'%g,r'\1&%s[0]\2'%g,s)
            if t!=s: T.append(t)
            t=re.sub(r'(=\s*)&%s\[0\](\s*[;,:)+])'%g,r'\1%s\2'%g,s)
            if t!=s: T.append(t)
        if len(T)==1 and not arr: return
        for t in T:
            for F in {fl,fl+' -fno-gcse','-O2 -fno-gcse','-O2'}:
                u=re.sub(r'// flags: .*','// flags: '+F,t); v=vary.score(u)[0]
                if v<z-1e-9: z,b=v,u
        ad=os.path.basename(f)[:8]
        if b: open('build/try/ti/done/%s.cpp'%ad if z==0 else '%s/%s.cpp'%(out,ad),'w').write(b)
        return ad,z0,z
    except Exception as e: return f,repr(e)[:90]
if __name__=='__main__':
    with mp.Pool(int(os.environ.get('J','4'))) as p:
        for r in p.imap_unordered(one,[(sys.argv[1],f) for f in sys.argv[2:]]):
            if r: print(*r,'EXACT' if r[-1]==0 else ('*' if len(r)==3 and r[2]<r[1] else ''),flush=True)
