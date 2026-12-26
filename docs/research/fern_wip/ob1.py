import nz1; from nz1 import *; _o=nz1._o
F.clear()
Z2=z+'extern "C" void fn_00adea8c(const char*, ...);\n'
TBS=['static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }\n']
NOW=['static inline s64 us() { return (u64)((double)tb() / tm.d); }\nstatic inline float now() { return (float)((us() + 999) / 1000) / 1000000.0f; }\n',
 'static inline float now() { s64 t = tb(); s64 u = (u64)((double)t / tm.d); s64 ms = (u + 999) / 1000; return (float)ms / 1000000.0f; }\n',
 'static inline s64 ms() { return ((s64)(u64)((double)tb() / tm.d) + 999) / 1000; }\nstatic inline float now() { return (float)ms() / 1000000.0f; }\n',
 'static inline u64 us() { return (u64)((double)tb() / tm.d); }\nstatic inline int msx(u64 u) { return 0; }\nstatic inline double now() { return (double)((float)(((s64)us() + 999) / 1000) / 1000000.0f); }\n']
OPT='struct Op { u32 z[13]; const char* nm; u32 z1; int pr; };\n'
OP2='static inline int pr(Op* o) { return o ? o->pr : -1; }\nstatic inline const char* nm(Op* o) { return o ? (*o->nm ? o->nm : 0) : %s; }\n'
import struct as _s
S0=cs(_s.unpack('>I',_o.read(0x1409670-2368,4))[0])
FM={}
def toc(a):
    import subprocess
    out=subprocess.run(['python3',os.environ['S']+'/tocs.py',a],capture_output=True,text=True).stdout
    return [int(m,16) for m in re.findall(r'^\w+ r\d+ (0120\w+)',out,re.M)]
FAM={'A':'00ad8554 00ad95d8 00ad9700 00ad9f98','B':'00ad867c 00ad879c','C':'00ad88bc','D':'00ad89d4','E':'00ad8af4 00ad9d28 00ad9e60','F':'00ad8c2c 00ad9828 00ad9968 00ad9aa8 00ad9be8','G':'00ad94c0'}
SIG={'A':('P2OpPKcyyi','Op* o, const char* s, u64 a, u64 b, int c','%F, now(), %X, PR, a, b, s, c'),
'B':('P2OpPKcyS2_','Op* o, const char* s, u64 a, const char* t','%F, now(), %X, PR, s, a, t'),
'C':('P2OpPKcS2_','Op* o, const char* s, const char* t','%F, now(), %X, PR, s, t'),
'D':('P2OpPKcS2_S2_','Op* o, const char* s, const char* t, const char* u','%F, now(), s, PR, t, u'),
'E':('P2Op','Op* o','%F, now(), %X, PR, NM'),
'F':('P2Opyy','Op* o, u64 a, u64 b','%F, now(), %X, PR, a, b, NM'),
'G':('PKcyyiS0_','const char* s, u64 a, u64 b, int c, const char* t','%F, now(), t, a, b, s, c')}
for fam,ads in FAM.items():
  sg,ps,ar=SIG[fam]
  for a in ads.split():
    st_=toc(a); st_=[x for x in st_ if 0x1208000<=x<0x1209000]
    f0=[x for x in st_ if _o.read(x,1)==b'%'][0]; oth=[x for x in st_ if x!=f0 and _o.read(x,20).split(b'\0')[0].decode()!=eval(S0)]
    for nw in NOW:
     for w in range(3):
      for td in ('extern Tm tm __asm__("lbl_TM");\n',):
       pre=''
       q=ar.replace('%F',cs(f0)).replace('%X',cs(oth[0]) if oth else '')
       if w==0: q=q.replace('PR','pr(o)').replace('NM','nm(o)')
       elif w==1: q=q.replace('PR','o ? o->pr : -1').replace('NM','o ? (*o->nm ? o->nm : 0) : '+S0)
       else:
         pre='float t0 = now(); '; q=q.replace('now()','t0')
         if 'PR' in q: pre+='int p = -1; '
         if 'NM' in q: pre+='const char* n = 0; if (o) { p = o->pr; if (*o->nm) n = o->nm; } else n = %s; '%S0
         elif 'PR' in q: pre+='if (o) p = o->pr; '
         q=q.replace('PR','p').replace('NM','n')
       C(a,sg,Z2+'struct Tm { double d; };\n'+td+TBS[0]+nw+OPT+OP2%S0+'void f(%s) { %sfn_00adea8c(%s); }'%(ps,pre,q))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],14 if a in ('00ad8af4','00ad88bc') else 5); print([(x[0],x[2][-7:-4]) for x in r][:4])
