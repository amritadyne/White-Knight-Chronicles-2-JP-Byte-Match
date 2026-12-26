import nl6; from nl6 import *
Z=[body(s) for l,s in F['00b850ac']]
F.clear(); R={}
for z in Z[:4]+Z[4:8]+[Z[12]]:
  for ds in (0,1):
    for ss in (0,1,2,3):
      t=z
      if ds: t=t.replace('u8* d)','u32 d)'); t=re.sub(r'\bd\[(\w)\] =',r'*(u8*)(d + \1) =',t).replace('u8* a = d + ','u32 a = d + ').replace('u8* b = d + ','u32 b = d + ').replace('u8* c = d + ','u32 c = d + ').replace('u8* e = d + ','u32 e = d + '); t=re.sub(r'\*([abce]) =',r'*(u8*)\1 =',t)
      if ss==1: t=t.replace('const u8* s,','u32 s,').replace('const u8* q = s;','u32 q = s;'); t=re.sub(r'q\[([^\]]+)\]',r'*(u8*)(q + \1)',t)
      if ss==2: t=t.replace('const u8* s,','u32 s,').replace('const u8* q = s;',''); t=re.sub(r'q\[([^\]]+)\]',lambda m:'*(u8*)(s + %s)'%(m[1] if 'x' in m[1] else 'x * 4 + '+m[1]),t).replace('q += 4;','')
      if ss==3: t=t.replace('const u8* q = s;','u32 q = (u32)s;'); t=re.sub(r'q\[([^\]]+)\]',r'*(u8*)(q + \1)',t)
      R.setdefault(('j' if ss in(1,2) else 'PKh')+('j' if ds else ('Ph')),[]).append(t)
for k,v in R.items(): C('00b850ac',k,*v)
if __name__=='__main__': main()
