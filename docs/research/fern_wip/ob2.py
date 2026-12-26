import ob1; _o=ob1._o; from ob1 import *
F.clear()
NMS=['const char* n = 0; if (o->nm && *o->nm) n = o->nm; return n;','const char* n = 0; if (*o->nm) n = o->nm; return n;','if (*o->nm) return o->nm; return 0;','return *o->nm ? o->nm : 0;','return o->nm[0] == 0 ? 0 : o->nm;']
FN=['static inline const char* nm(Op* o) { return o ? gn(o) : ""; }\n','static inline const char* nm(Op* o) { if (o) return gn(o); return ""; }\n','static inline const char* nm(Op* o) { const char* n = 0; if (!o) n = ""; else if (*o->nm) n = o->nm; return n; }\n','static inline const char* nm(Op* o) { const char* n = 0; if (o) { if (*o->nm) n = o->nm; } else n = ""; return n; }\n']
for a,fam in (('00ad8af4','E'),('00ad8c2c','F')):
  sg,ps,ar=SIG[fam]; st_=[x for x in toc(a) if 0x1208000<=x<0x1209000]
  f0=[x for x in st_ if _o.read(x,1)==b'%'][0]; oth=[x for x in st_ if x!=f0 and _o.read(x,1)!=b'\0']
  for nw in (NOW[0],):
   for g in NMS:
    for fi,fn in enumerate(FN):
     if fi>1 and g!=NMS[0]: continue
     for w in range(5):
       pre=['','int p = -1; const char* n; if (o) { p = o->pr; n = gn(o); } else n = ""; ','const char* n; int p; if (o) { n = gn(o); p = o->pr; } else { n = ""; p = -1; } ','const char* n = o ? gn(o) : ""; int p = o ? o->pr : -1; ','int p = o ? o->pr : -1; const char* n = nm(o); '][w]
       q=ar.replace('%F',cs(f0)).replace('%X',cs(oth[0])).replace('PR','pr(o)' if w==0 else 'p').replace('NM','nm(o)' if w==0 else 'n')
       for v in ('','volatile '):
         if v and w not in (1,2): continue
         C(a,sg,Z2+'struct Tm { double d; };\nextern Tm tm __asm__("lbl_TM");\n'+TBS[0]+nw+OPT+'static inline int pr(Op* o) { return o ? o->pr : -1; }\nstatic inline const char* gn(Op* o) { %s }\n'%g+fn+'void f(%s) { %sfn_00adea8c(%s); }'%(ps,pre,q))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],34); print([(x[0],x[2][-7:-4]) for x in r][:4])
