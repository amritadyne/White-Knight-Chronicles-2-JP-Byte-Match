# absx.py: abs(x ^ K) - 1 >> n & mask [+ c] back into comparisons; several equal returns into one exit
import re
from loops import bal
def absx(s):
    out=''; 
    while True:
        m=re.search(r'\(*__builtin_abs\(',s)
        if not m: return out+s
        k=s.index('__builtin_abs(',m.start()); e=bal(s,k+13); E=s[k+14:e]
        n=re.match(r'\) \+ -1\) >> (\d+)\) & 0x([0-9a-f]+)\)(?: \+ (-?\d+)\))?',s[e:])
        if not n: out+=s[:e]; s=s[e:]; continue
        need=3+(n[3] is not None); op=k-m.start()
        if op<need: out+=s[:e]; s=s[e:]; continue
        st=k-need; d=0; X=None
        for i in range(len(E)-1,-1,-1):
            if E[i]==')': d+=1
            elif E[i]=='(': d-=1
            elif E[i]=='^' and d==0: X=(E[:i].strip(),E[i+1:].strip()); break
        c='%s != %s'%X if X else '%s != 0'%E; mk=int(n[2],16); a=int(n[3] or 0)
        if mk in (0xff,1) and a==0: r='(%s)'%c.replace(' != ',' == ',1) if not X else '(%s == %s)'%X
        elif mk==0xff: r='(%s ? %d : %d)'%(c,a,a+1)
        else: r='(%s ? %d : %d)'%(c,a,mk+a)
        out+=s[:st]+r; s=s[e+n.end():]
def oneexit(s):
    """return E; written several times, the last one closing the function: goto the last"""
    i=s.index('fn_@A('); j=s.rfind('return ',i)
    if j<0: return s
    k=s.index(';',j); R=s[j:k+1]
    if s.count(R,i)<2 or not re.search(r'->|\(',R): return s
    if s[k+1:].strip() not in ('}\n}','}'): return s
    return s[:i]+s[i:j].replace(R,'goto done_;')+'done_: '+s[j:]
if __name__=='__main__':
    import sys,os,vary
    for f in sys.argv[1:]:
        s=vary.resolve(open(f).read()); z0=vary.score(s)[0]; R=[]
        try: t=absx(s); R=[(vary.score(x)[0],n,x) for n,x in (('abs',t),('abs+exit',oneexit(t)),('exit',oneexit(s))) if x!=s]
        except Exception as e: print(f,repr(e)[:80]); continue
        if not R: continue
        z,n,x=min(R,key=lambda r:r[0]); a=re.search(r'// for: (\w+)',s)[1]; print(a,z0,[(r[0],r[1]) for r in R],flush=True)
        if z<z0:
            o='build/try/ti/done/' if z==0 else 'build/menu/uz/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(x)
