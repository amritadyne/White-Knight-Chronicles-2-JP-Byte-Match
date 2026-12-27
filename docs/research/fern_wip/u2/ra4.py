import itertools
src0=open(__import__("os").environ["S"]+"/u2/ra2.py").read(); exec(src0[:src0.index("V=[]\nAD=")]); exec(src0[src0.index("src=open(S+'/u2/ra1.py')"):src0.index("V=[]\nfor w in W+")])
V=[]
for w in W+['fm','fn','fo','fp','fq','fr']:
 for ps in ('f3(t, l->m_16, t->m_16)','f3((void*)l->m_16, (u32)t, t->m_16)','f5(l->m_16, t, t->m_16)'):
  for rt in ('int','u16','s16'):
    for ls in ('Ls* l = t->m_52 ? (Ls*)f3(t, t->m_52, t->m_16) : 0; if (!l) return 0; ','if (!t->m_52) return 0; Ls* l = (Ls*)f3(t, t->m_52, t->m_16); if (!l) return 0; ','Ls* l = 0; if (t->m_52) l = (Ls*)f3(t, t->m_52, t->m_16); if (l) RR; return 0;'):
     for k in range(3):
      R='return %s((const int*)%s, l->m_10, id)'%(w,ps)
      body=ls.replace('RR',R) if 'RR' in ls else ls+R+';'
      if k==0: x='%s f(const Hd* t, const char* s) { int id = fn_00b63da8(s); %s }'%(rt,body); 
      if k==1: x='static inline %s in(const Hd* t, int id) { %s }\nint f(const Hd* t, const char* s) { return in(t, fn_00b63da8(s)); }'%(rt,body)
      if k==2: x='static inline %s in(const Hd* t, int id) { %s }\nu16 f(const Hd* t, const char* s) { int id = fn_00b63da8(s); return in(t, id); }'%(rt,body)
      V.append(h2+fns+x+'\n// as ._Z1fPK2HdPKc 00b63c9c\n')
go('00b63c9c',V)
