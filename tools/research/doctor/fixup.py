"""Automatic repairs suggested by the doctor: literals(n, source), define(source)."""
from vt import *
from difflib import SequenceMatcher
def tocs(n,obj):
    """{our symbol: original address} by aligning the TOC loads"""
    a=int(n,16); X=L.original(a); o=Object(obj)
    text=L.objdump(['-dr',obj]); m=re.search(rf'^[0-9a-f]+ <\.fn_{n}>:\n(.*?)(?:\n\n|\Z)',text,re.S|re.M)
    slots={off:(s if isinstance(s,dict) else o.symbols[s] if isinstance(s,int) else {'name':s}) for sec,rs in o.relocations.items() if o.sections[sec]['name']=='.toc' for off,_,s in rs}
    I=L.instructions(m[1]); ys=[]
    for h,t in I:
        g=re.search(r'<TOC16\S* \.toc(?:\+0x([0-9a-f]+))?>',t); ys.append(slots.get(int(g[1] or '0',16),{}).get('name') if g and t.startswith('lwz') else None)
    kx=['toc' if x[3] and x[0]=='lwz' and '(r2)' in x[4] else x[0] for x in X]; ky=['toc' if y else re.split(r'[ +-]',L.clean(t))[0] for y,(h,t) in zip(ys,I)]; M={}
    for op,i1,i2,j1,j2 in SequenceMatcher(None,kx,ky,autojunk=False).get_opcodes():
        if op=='equal':
            for i,j in zip(range(i1,i2),range(j1,j2)):
                if ys[j]: M.setdefault(ys[j],X[i][3])
    return M
def string(p):
    try: b=L.asm.O.read(p,200).split(b'\0')[0]
    except Exception: return None
    if len(b)<2 or not all(32<=c<127 or c in(10,9) for c in b): return None
    return '"'+b.decode().replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
def literals(n,s,obj=None):
    M=tocs(n,obj or f'build/doctor/{n}.o'); k=0
    for g,p in M.items():
        q=string(int(p,16)) if p and p!='?' else None
        if q and re.search(r'extern (const )?char %s\[\];'%g,s): s=re.sub(r'extern (const )?char %s\[\];\n'%g,'',s); s=re.sub(r'\(void\*\)\(%s\)'%g,lambda m:'(void*)'+q,s); s=re.sub(r'\(u32\)\(%s\)'%g,lambda m:'(u32)'+q,s); s=re.sub(r'\b%s\b'%g,lambda m:'((char*)%s)'%q,s); k+=1
    return s,k
def define(s,names=None): return re.sub(r'^extern (unk_\w+ g_\w+;)$',lambda m:m[1] if names is None or re.search(r'g_\w+;',m[1])[0][:-1] in names else m[0],s,flags=re.M)
