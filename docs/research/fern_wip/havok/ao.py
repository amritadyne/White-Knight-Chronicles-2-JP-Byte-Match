# ao.py: edit helper. ed(file,item).opt('ID',[..]).rep(a,b).save()
import os,ast
class ed:
  def __init__(s,f,w):
    s.f=os.environ['S']+'/'+f; t=open(s.f).read(); i=t.index("if w=='%s'"%w); j=t.find("\nif w=='",i+5); j=len(t) if j<0 else j
    s.a,s.b,s.c=t[:i],t[i:j],t[j:]
  def opt(s,k,L):
    n=s.b.count(k+'=['); assert n==1,(k,n)
    s.b=s.b.replace(k+'=[',k+'=['+''.join(repr(x)+',' for x in L)); return s
  def new(s,k,L): s.b=s.b.rstrip(); assert s.b[-1]==')'; s.b=s.b[:-1]+', '+k+'='+repr(L)+')\n'; return s
  def set(s,k,L):
    import re; m=re.search(r'\b'+k+r"=\[('(?:[^'\\]|\\.)*',?\s*|\"(?:[^\"\\]|\\.)*\",?\s*)*\]",s.b); assert m,k; s.b=s.b[:m.start()]+k+'='+repr(L)+s.b[m.end():]; return s
  def rep(s,a,b,n=1): assert a in s.b,a; s.b=s.b.replace(a,b,n) if n else s.b.replace(a,b); return s
  def save(s): t=s.a+s.b+s.c; ast.parse(t); open(s.f,'w').write(t)
