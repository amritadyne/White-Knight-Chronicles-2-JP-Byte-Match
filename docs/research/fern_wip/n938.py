import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n937 import *
def ui(dec,use,keep=()):
  def f(t):
    i=t.index(FDL); h,b=t[:i],t[i+len(FDL):]
    u=[0]
    def s(m):
      u[0]+=1; return 'fi' if u[0] in keep else use
    b=re.sub(r'(?<!->)\bfd\b',s,b)
    return h+dec+b
  return f
U={'c':ui('  const int fi = p->fd();\n','(u32)fi'),'n':ui('  int fi = p->fd();\n','(u32)fi'),
'x':ui('  int fi = p->fd(); const u32& fu = (u32)fi;\n','fu')}
for k in range(1,15): U['k%d'%k]=ui('  int fi = p->fd();\n','(u32)fi',(k,))
U['m']=ui('  int fi = p->fd(); u32 fu; fu = fi;\n','fu')
if __name__=='__main__':
  J=[(tr(W,U[k]),k) for k in U]; ev([j for j in J if j[0]],out='w_38'); print(spn(J[0][0],(464,468)))
  print([m.group(0) for m in re.finditer(r'.{14}(?<!->)\bfd\b.{8}',BASE[BASE.index(FDL):])])
