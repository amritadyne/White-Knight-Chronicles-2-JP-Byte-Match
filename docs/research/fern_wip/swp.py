"""swp.py ADDR...: member and local type swaps on build/try/ke/ADDR.cpp, two rounds; keeps the best"""
import sys,re,os,io,contextlib,itertools,fam
ALT={'u8':['bool','char'],'bool':['u8'],'int':['u32','void*','bool&'],'u32':['int','void*'],'void*':['int'],'u16':['short'],'char*':['int']}
def score(a,T):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): fam.sv(a,T,1)
    g=re.search(r"\((\d+), '([^']*)'",b.getvalue()); return (int(g[1]),g[2]) if g else (99999,'')
for ad in sys.argv[1:]:
    f=f'build/try/ke/{ad}.cpp'; s=open(f).read(); a=int(ad,16)
    best=score(a,{'0':s})[0]; first=best; log=[]
    for rnd in range(3):
        T={'0':s}
        # struct members, one at a time
        for m in re.finditer(r'(?<=[{;(,]) ?(u8|bool|int|u32|void\*|u16|char\*) (\w+)(?=[;,)]| = )',s):
            for alt in ALT.get(m[1],[]):
                if alt=='bool&': continue
                if m[2] in('type','value') : continue
                T[f'{m[1]}>{alt} {m[2]}@{m.start()}']=s[:m.start(1)]+alt+s[m.end(1):]
        # neighbouring statement swaps
        i=s.rfind('\nint fn_') if '\nint fn_' in s else s.rfind('fn_'+ad+'(')
        body=s[i:]; st=[m.start() for m in re.finditer(r'; ',body)]
        for x,y,z in zip(st,st[1:],st[2:]):
            p,q=body[x+2:y+1],body[y+2:z+1]
            if re.search(r'[{}]|return|for ',p+q): continue
            T[f'swap {p[:18]}|{q[:18]}']=s[:i]+body[:x+2]+q+' '+p+body[z+1:]
        for m in re.finditer(r'(?<=[;{}] )([^;{}]*?)\(a\+\+\)([^;{}]*;)',body):
            if 'for ' in m[1] or 'if (' in m[1] or 'a++' in m[2]: continue
            j=i+m.start()
            for nm,u in (('split',f'{m[1]}(a){m[2]} a++;'),('bsplit','{ '+f'{m[1]}(a){m[2]} a++;'+' }')):
                if nm=='bsplit' and re.match(r'(\w+\*?&?) \w+ = ',m[1]): continue
                T[f'{nm} {m[1][:20]}']=s[:j]+u+s[j+len(m[0]):]
        k0=0
        while '(a++)' in body and 'for (' not in body and 'a++' not in body.replace('(a++)',''):
            u=body
            n=0
            while '(a++)' in u: u=u.replace('(a++)','(&a[%d])'%n,1); n+=1
            if not re.search(r'\(a\)|\ba \+=|\(a, ',u): T['index']=s[:i]+u
            break
        for m in re.finditer(r'\b(\w+(?:(?:->|\.)\w+)*)(\+\+|--);',body): T[f'inc {m[1]}']=s[:i]+body[:m.start()]+f'{m[1]} = {m[1]} {m[2][0]} 1;'+body[m.end():]
        for m in re.finditer(r'\b(int|u32|bool|u8|void\*|char\*) (\w+) = ([^;{}]*); ',body):   # inline a local used once
            r=body[m.end():]
            if len(re.findall(rf'\b{m[2]}\b',r))==1: T[f'inl {m[2]}']=s[:i]+body[:m.start()]+re.sub(rf'\b{m[2]}\b',lambda _:m[3],r,count=1)
        sc,k=score(a,T)
        if sc>=best: break
        s=T[k]; best=sc; log.append(k)
    open(f,'w').write(s)
    print(ad,first,'->',best,log,flush=True)
