import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n700 import *
B='''char ac[32]; char* ep; @1char* p = ac;
  if (f.ne(l)) { if (@G == '+') { *p++ = '+'; ++f; } else if (@G == '-') { *p++ = '-'; ++f; } }
  bool sd = false;
  for (; f.ne(l) && @G == '0'; ++f) sd = true;
  if (sd) *p++ = '0';
  for (@P; f.ne(l) && '0' <= @G && @G <= '9'; @S) { *p = @G; if (p < @Q) ++p; }
  if (!sd) p = ac;
  *p = 0;
  @2@R an = sto_A(ac, &ep, 10, &er);
  u32 st = 0;
  if (f.eq(l)) st |= 1;
  if (ep == ac || er != 0 || an < lo || hi < an) st |= 2; else v = an;
  return st;'''
a='0104beb8'; J=[]
for e in (0,1):
 for pn,(p,q) in {'0':('char* const pe = &ac[31]','pe'),'1':('','&ac[31]')}.items():
  for s in ('++f, sd = true','sd = true, ++f'):
   for R in ('int','long'):
    for h in ('','E c; '):
     b=B.replace('@1','int er = 0; ' if e==0 else 'int er; ').replace('@2','' if e==0 else 'er = 0; ').replace('@P',p).replace('@Q',q).replace('@S',s).replace('@R',R)
     t,sy=mk(a,'char',b); t=t.replace('int getint(Ii','u32 getint(Ii').replace('int Tg_%s::getint'%a,'u32 Tg_%s::getint'%a)
     if h: continue
     J.append((t,'%d%s%s%s'%(e,pn,s[0],R[0])))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:10],str(r[-1])[:200]); open(S+'/gi_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/gi_%s.sy'%a,'w').write(sy); print(run(a,sy,J,['-O2'])[:2])
