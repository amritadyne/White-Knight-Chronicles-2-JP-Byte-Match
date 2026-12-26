import ob1; _o=ob1._o; from ob1 import *
F.clear()
D8=('static inline void* c(const char* s) { if (s[0] != 0) return (void*)s; return 0; }\n','o ? c(o->nm) : (void*)""','o ? o->pr : -1')
for fam in 'EF':
 for a in FAM[fam].split():
  sg,ps,ar=SIG[fam]; st_=[x for x in toc(a) if 0x1208000<=x<0x1209000]
  f0=[x for x in st_ if _o.read(x,1)==b'%'][0]; oth=[x for x in st_ if x!=f0 and _o.read(x,1)!=b'\0']
  q=ar.replace('%F',cs(f0)).replace('%X',cs(oth[0])).replace('PR',D8[2]).replace('NM',D8[1])
  C(a,sg,Z2+'struct Tm { double d; };\nextern Tm tm __asm__("lbl_TM");\n'+TBS[0]+NOW[0]+OPT+D8[0]+'void f(%s) { fn_00adea8c(%s); }'%(ps,q))
# op creators
OP='''struct Nm { const char* s; u32 h; };
struct At { u32 z[5]; u32 fl; };
struct Bf { u64 z[32]; u64 a, b; };
struct Op { u32 z[16]; int ty; int er; Nm nm; u32 z80; u32 w84; u32 z2[6]; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[5]; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T;
'''
STB=stf('Op*','fn_00acf5e4',['T*','At*'])+stf('Op*','fn_00ad20bc',['T*','Op*'])+stf('Op*','fn_00ad2178',['T*','Op*'])
HS=['static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }\n','static inline void sn(Nm* n, const char* s) { Nm x; x.s = s; x.h = fn_00aceee0(s); *n = x; }\n']
FS=['static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }\n']
for a,ty in (('00ad35b8',15),('00ad371c',14)):
 for hs in HS:
  for ch in ('path == 0 || *path == 0','path == 0 || path[0] == \'\\0\'','!path || !*path'):
   for lk in ('unlikely(%s)','%s'):
    for l2 in ('at && unlikely((at->fl & ~0x880) != 0)','unlikely(at != 0 && (at->fl & ~0x880) != 0)','at != 0 && (at->fl & ~0x880)'):
     for ini in ('o->ty = %d; o->st = 1; sn(&o->nm, path); '%ty,):
      for w in range(3):
       b=['if (%s) return fail(t, o, 0x80010705); if (%s) return fail(t, o, 0x80010707); return fn_00ad2178(t, o);'%(lk%ch,l2),'if (%s) { o->er = 0x80010705; return fn_00ad20bc(t, o); } if (%s) { o->er = 0x80010707; return fn_00ad20bc(t, o); } return fn_00ad2178(t, o);'%(lk%ch,l2),'if (%s) o->er = 0x80010705; else if (%s) o->er = 0x80010707; else return fn_00ad2178(t, o); return fn_00ad20bc(t, o);'%(lk%ch,l2)][w]
       C(a,'P1TP2AtPKc',z+OP+STB+hs+FS[0]+'Op* f(T* t, At* at, const char* path) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; %s%s }'%(ini,b))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40); print([(x[0],x[2][-7:-4]) for x in r][:5])
