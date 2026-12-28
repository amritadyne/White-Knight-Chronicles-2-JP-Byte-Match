from co24 import *
LPS.update({'b':'for (c = l - f; ; ) { if (c == 0) break; s.resize(c); @@ }','e':'c = l - f; if (c != 0) for (;;) { s.resize(c); @@ if (c == 0) break; }','f':'c = l - f; if (c != 0) do { s.resize(c); @@ } while (c != 0);','k':'for (c = l - f; c != 0; ) { s.resize(c); @@ }','m':'for (c = l - f; 0 < (u32)c; ) { s.resize(c); @@ }','p':'c = l - f; a_: if (c != 0) { s.resize(c); ~~ goto a_; }','r':'c = l - f; for (; ; ) { if (c != 0) { s.resize(c); @@ } else break; }'})
AS.update({'q':'const u32& k = @; c = k; if (!(^)) continue; break;','s':'const u32& k = c = @; if (^) break;','t':'u32 k; c = k = @; if (^) break;','u':'const u32& k = @; c = k; if (^) break; else continue;'})
def m25(a,q,i,e,t,lo,o='t',r='0',d=0,x=0):
  s=m24(a,q,i,e,t,'g',o=o,r=r,d=d)
  if x: s=s.replace(LL[0].replace('@',EX[e][0]),LL[x].replace('@',EX[e][0]))
  L=LPS[lo]; T=TT['Z'+a+q].replace('@',C); T=T.replace('const u32& k = ','const %s& k = '%TY[t[3]]).replace('u32 k = ','%s k = '%TY[t[3]])
  old=LPS['g'].replace('@@',T); assert old in s,(a,q,t,lo)
  return s.replace(old,L.replace('@@',T).replace('~~',T.replace('break;','goto b_;')))if lo!='p' else s.replace(old,L.replace('~~',T.replace('break;','goto b_;'))+' b_:;')
def runj2(J,top=24,flt=lambda r:True):
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:(ordr(j[0]),fe(j[0]),),J))
  d=defaultdict(list)
  for r,j in zip(R,J):
    if r[1] and flt(r): d[(r[0],r[1][3])].append(j[1])
  for k in sorted(d,key=lambda k:(k[0] is None or k[0][0]!='zkbge' or not k[0][1] or k[0][1][-1]!='kzble',k[1]))[:top]: print(k,len(d[k]),d[k][:7])
if __name__=='__main__':
  J=[(m25(a,q,'0',e,t,lo),a+q+str(e)+t+lo) for a in '1235qstu' for q in 'abE' for e in (0,1) for t in ('uiii',) for lo in 'gdbefkmprh']
  J+=[(m25(a,q,'0',e,t,lo),a+q+str(e)+t+lo) for a in '1st' for q in 'ab' for e in (0,1) for t in ('uiiu','uiui','uiuu') for lo in 'gbfpr']
  print(len(J)); runj2(J)
