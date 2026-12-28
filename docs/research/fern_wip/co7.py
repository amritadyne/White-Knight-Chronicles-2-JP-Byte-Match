from co5 import *
SZ=[x for x in re.findall(r'[^\n]*\bsize\(\) const[^\n]*',PRE)]
SS={'0':'s.size()','c':'*(u32*)((char*)&s + 20)','v':'*(volatile u32*)&s.m_n','i':'(u32)*(int*)((char*)&s + 20)','b':'((Sz_*)&s)->n','r':'({ const Bs<E>& r_ = s; r_.size(); })','p':'({ Bs<E>* r_ = &s; r_->m_n; })','s':'(u32)((Sy_*)&s)->n'}
XT_='struct Sz_ { char p[20]; u32 n; };\nstruct Sy_ { char p[20]; int n; };\n'
FE={'0':'s.resize(c);','k':'{ Bs<E>* q_ = &s; q_->resize(c); }','n':'{ u32 k_ = c; s.resize(k_); }'}
if __name__=='__main__':
  print(SZ)
  J=[]
  for l,c,r,x,ft,e in itertools.product('akw','1238',('0','b','f'),SS,('0','i'),FE):
    s=(HP+XT_+b_+FT[ft].replace('s.resize(c);\n  return',FE[e]+'\n  return').replace('@@',lv(l,c).replace('s.size()',SS[x],2) if 0 else lv(l,c))).replace(RO,RZ[r])
    i=s.rindex('for (c = l') if l!='w' else s.rindex('c = l - f; while'); 
    h,t=s[:i],s[i:]
    j=t.index(' if ('); t=t[:j]+t[j:].replace('s.size()',SS[x],1)
    J.append((h+t,l+c+r+x+ft+e))
  ev(J,out='co7',top=10); show(open(S+'/co7.cpp').read(),w=150)
