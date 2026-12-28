# ret.py LO HI [K/N]: near-misses again with other return and parameter types for the callees and for
# the function itself: a call result converted with a cast keeps a copy of r3 that a callee declared
# with the right type doesn't. Env MX (highest score), MN. Climbs while it gains.
import os,sys,re,glob,bat,conv
S=conv.S; conv.MX=int(os.environ.get('MX','40'))
DE=re.compile(r'((?:const |struct |unsigned |signed |long )*\w+(?:\s*[*&]+)?)(\s*(?:__attribute__\(\([^)]*\)\)\s*)?)\b((?:fn|stub)_[0-9a-f]{8})\(([^(){};]*)\)(\s*throw\(\))?(\s*[;{,])')
INT=('u32','int','u64','long long','bool','u8','void*')
def variants(s):
    out=[]
    for m in DE.finditer(s):
        rt=re.sub(r'\s+([*&])',r'\1',m[1].strip()); n=m[3]
        if rt.split()[0] in('return','new','else','goto','case'): continue
        head,tail=s[:m.start()],s[m.end():]
        def dec(t,ps=None,th=None):
            d=t+m[2]+(' ' if not m[2] or not m[2][0].isspace() else '')+n+'('+(m[4] if ps is None else ps)+')'+((m[5] or '') if th is None else th)+m[6]
            tl=tail
            if m[6].strip()=='{':
                tl=re.sub(r'^ '+re.escape(rt)+r' r;',lambda _:' '+t+' r;',tail)
            return d,tl
        use=re.compile(r'\((?:struct )?(\w+\s*\**)\)\s*'+n+r'\(')
        for c in {x[1].replace(' ','') for x in use.finditer(tail)}:
            if c==rt: continue
            d,tl=dec(c); T=c.rstrip('*'); f='' if T in('u32','int','char','void','u8','u16','u64','s8','s16','bool','float') else 'struct %s;'%T
            tl=re.sub(r'\('+re.escape(c)+r'\)\s*'+n+r'\(',n+'(',tl)
            i=head.rfind('\n')+1; out.append(head[:i]+f+('\n' if f else '')+head[i:]+d+tl)
        if rt!='void':
            for t in INT:
                if t==rt: continue
                d,tl=dec(t)
                if '*' in rt or t=='void*': tl2=re.sub(r'(?<![\w)])'+n+r'\(','(%s)%s('%(rt,n),tl)
                else: tl2=tl
                out.append(head+d+tl2)
        ps=m[4].split(',') if m[4].strip() not in('','void') else []
        for k,p in enumerate(ps):
            q=re.fullmatch(r'(\s*)(u32|int|u64|long long|u8|bool|u16|s16|s8)(\s+\w+)?',p)
            if q:
                for t in ('u32','int','u64','long long','u8','u16','bool'):
                    if t!=q[2]:
                        a=ps[:]; a[k]=q[1]+t+(q[3] or ''); d,tl=dec(m[1].strip(),','.join(a)); out.append(head+d+tl)
        if m[6].strip()!='{': d,tl=dec(m[1].strip(),None,'' if m[5] else ' throw()'); out.append(head+d+tl)
    m=re.search(r'(?m)^((?:const |struct )*\w+(?:\s*\*)?)\s*\bf\(',s)
    if m:
        for t in ('void','u32','int','u64','bool','u8'):
            if t!=m[1]:
                x=s[:m.start()]+t+' f('+s[m.end():]; out.append(x)
    # single exit: if (e) return e;  ->  if (!e) { ... e = r; } return e;
    for m in re.finditer(r'if \((\w+)\) return \1; (.*) return (\w+); \}',s): out.append(s[:m.start()]+'if (!%s) { %s %s = %s; } return %s; }'%(m[1],m[2],m[1],m[3],m[1])+s[m.end():])
    return out
conv.variants=variants
if __name__=='__main__':
    lo,hi=int(sys.argv[1],16),int(sys.argv[2],16); k,n=(map(int,sys.argv[3].split('/'))) if len(sys.argv)>3 else (0,1)
    fs={}
    for f in glob.glob(S+'/best/*.cpp')+glob.glob(S+'/tym/p*_*.cpp')+glob.glob(S+'/keep/*.cpp'):
        a=f[-12:-4]
        if re.fullmatch('[0-9a-f]{8}',a) and lo<=int(a,16)<hi and a not in conv.have: fs.setdefault(a,[]).append(f)
    for i,a in enumerate(sorted(fs)):
        if i%n==k:
            try: conv.run(a,sorted(fs[a],key=os.path.getmtime,reverse=True))
            except Exception as e: print(a,'err',repr(e)[:80],flush=True)
    print('done',len(fs))
