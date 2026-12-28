# edit helper: E('s11.py','3') -> section text; .r(a,b) replace, .o(NAME,*opts) add options at list head, .save()
import os,re
S=os.environ['S']
class E:
    def __init__(z,f,w):
        z.f=S+'/'+f; z.s=open(z.f).read(); z.i=z.s.index("if w=='%s'"%w); j=z.s.find("if w=='",z.i+5); z.j=len(z.s) if j<0 else j; z.u=z.s[z.i:z.j]
    def r(z,a,b,n=1):
        assert a in z.u,a[:80]; z.u=z.u.replace(a,b,n); return z
    def ra(z,a,b): return z.r(a,b,-1)
    def o(z,n,*op):
        k=n+"=["; t=''.join(repr(x)+',' for x in op)
        m=re.search(r'(?<![A-Za-z0-9_])'+re.escape(k),z.u)
        if m: z.u=z.u[:m.end()]+t+z.u[m.end():]
        else:
            e=z.u.rstrip(); assert e.endswith(')'); z.u=e[:-1]+','+n+'=['+t+'])\n'
        return z
    def only(z,n,*op):
        if not re.search(r'(?<![A-Za-z0-9_])'+n+r'=\[',z.u): return z.o(n,*op)
        z.u=re.sub(r'(?<![A-Za-z0-9_])'+n+r"=\[(?:'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"|[^\]'\"])*\]",lambda m:n+'=['+','.join(map(repr,op))+']',z.u,1); return z
    def save(z):
        t=z.s[:z.i]+z.u+z.s[z.j:]; compile(t,z.f,'exec'); open(z.f,'w').write(t)
