import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n802 import *
def en(k):
  def f(t):
    t=t.replace('int& st','Is& st')
    ops={0:'static inline Is& operator|=(Is& a, Is b) { return a = (Is)((int)a | (int)b); }\n',1:'static inline Is& operator|=(Is& a, Is b) { a = (Is)((int)a | (int)b); return a; }\n',2:'static inline Is operator|(Is a, Is b) { return (Is)((int)a | (int)b); }\nstatic inline Is& operator|=(Is& a, Is b) { a = a | b; return a; }\n',3:'static inline Is operator|(Is a, Is b) { return (Is)((int)a | (int)b); }\nstatic inline Is& operator|=(Is& a, const Is& b) { a = a | b; return a; }\n'}[k%4]
    t=t.replace('union Uo_A { int i; u32 u; };','enum Is { goodbit = 0, eofbit = 1, failbit = 2, badbit = 4 };\n'+ops).replace('  int getint(','  Is getint(' if k<4 else '  int getint(')
    t=re.sub(r'\{ Uo_A o; o\.i = (getint\([^;]*\)); st \|= o\.u; \}',r'st |= \1;' if k<4 else r'st |= (Is)\1;',t).replace('st |= 2','st |= failbit').replace('st |= 1','st |= eofbit')
    return t
  return f
YS='_ZNK11Tg_0104cc0411do_get_dateE11Ii_0104cc04S0_%sR2IsP11Tm_0104cc04'
def D2(b):
  def f(t):
    a="""  if (st != 0) ;
  else if (!('0' <= *f && *f <= '9')) {
    if (o == 2) """
    assert a in t
    if b==1: return t.replace(a,a.replace("!('0' <= *f && *f <= '9')","*f < '0' || '9' < *f"))
    if b==2: return t.replace("!('0' <= *f && *f <= '9')","*f < '0' || '9' < *f")
    return t
  return f
if __name__=='__main__':
  J=[(mk5(1,0,s,itc=IB,f=comp4(inv,ref,tm,ios,en(k),D2(b)),SN=YS%'R11Io_0104cc04'),'%d%d%d'%(s,k,b)) for s in (0,2) for k in range(8) for b in range(3)]
  sc(J,Y=YS%'R11Io_0104cc04')
