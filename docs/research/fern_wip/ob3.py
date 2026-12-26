import ob1; _o=ob1._o; from ob1 import *
F.clear()
D=[ # (decl, prelude, name expr)
('','int p = -1; const char* n = 0; if (o) { const char* q = o->nm; p = o->pr; if (*q) n = q; } else n = ""; ','n','p'),
('','int p = -1; u32 n = 0; if (o) { p = o->pr; if (*o->nm) n = (u32)o->nm; } else n = (u32)""; ','(const char*)n','p'),
('','int p = -1; u64 n = 0; if (o) { p = o->pr; if (*o->nm) n = (u32)o->nm; } else n = (u32)""; ','(const char*)n','p'),
('struct P { const char* s; P() : s(0) {} void set(const char* x) { if (*x) s = x; } };\n','int p = -1; P n; if (o) { p = o->pr; n.set(o->nm); } else n.s = ""; ','n.s','p'),
('struct P { const char* s; P(const char* x) : s(0) { if (*x) s = x; } P(int) : s("") {} };\n','int p = o ? o->pr : -1; P n = o ? P(o->nm) : P(0); ','n.s','p'),
('struct P { const char* s; };\nstatic inline P gp(Op* o) { P r; r.s = 0; if (o == 0) r.s = ""; else if (*o->nm) r.s = o->nm; return r; }\n','','gp(o).s','o ? o->pr : -1'),
('struct P { const char* s; };\nstatic inline P gp(Op* o) { P r = { 0 }; if (o) { if (*o->nm) r.s = o->nm; } else r.s = ""; return r; }\n','','gp(o).s','o ? o->pr : -1'),
('static inline const char* c(const char* s) { if (s[0] != 0) return s; return 0; }\n','','o ? c(o->nm) : ""','o ? o->pr : -1'),
('static inline void* c(const char* s) { if (s[0] != 0) return (void*)s; return 0; }\n','','o ? c(o->nm) : (void*)""','o ? o->pr : -1'),
('static inline u32 c(u32 s) { if (*(char*)s) return s; return 0; }\n','','(void*)(o ? c((u32)o->nm) : (u32)"")','o ? o->pr : -1'),
('','','o == 0 ? "" : *o->nm ? o->nm : 0','o == 0 ? -1 : o->pr'),
('','','(const char*)(o == 0 ? (int)"" : *o->nm ? (int)o->nm : 0)','o == 0 ? -1 : o->pr'),
('','','o ? *o->nm == 0 ? 0 : o->nm : ""','o ? o->pr : -1'),
('','const char* n = 0; if (!o) n = ""; else { const char* q = o->nm; if (q[0] != 0) n = q; } ','n','o ? o->pr : -1'),
('','int p = -1; const char* n = 0; if (o != 0) { p = o->pr; if (o->nm[0]) { n = o->nm; } } if (o == 0) n = ""; ','n','p'),
('','int p = -1; const char* n = 0; if (o) { p = o->pr; if (likely(*o->nm)) n = o->nm; } else n = ""; ','n','p'),
('','int p = -1; const char* n = 0; if (o) { p = o->pr; if (*o->nm != 0) goto a; goto b; a: n = o->nm; } else n = ""; b: ','n','p'),
]
for a,fam in (('00ad8af4','E'),('00ad8c2c','F')):
  sg,ps,ar=SIG[fam]; st_=[x for x in toc(a) if 0x1208000<=x<0x1209000]
  f0=[x for x in st_ if _o.read(x,1)==b'%'][0]; oth=[x for x in st_ if x!=f0 and _o.read(x,1)!=b'\0']
  for d,pre,n,p in D:
   for vt in ('const char* nm;','u32 nm_;','const char nm[4];'):
    if vt!='const char* nm;' : continue
    for sf in (0,1):
     q=ar.replace('%F',cs(f0)).replace('%X',cs(oth[0])).replace('PR',p).replace('NM',n)
     pp=pre
     if sf: pp='float t0 = now(); '+pre; q=q.replace('now()','t0')
     C(a,sg,Z2+'struct Tm { double d; };\nextern Tm tm __asm__("lbl_TM");\n'+TBS[0]+NOW[0]+OPT+d+'void f(%s) { %sfn_00adea8c(%s); }'%(ps,pp,q))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],34); print([(x[0],x[2][-7:-4]) for x in r])
