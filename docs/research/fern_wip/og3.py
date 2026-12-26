import bat,re,os,itertools
S=os.environ['S']
import ga_404c as g
base={a:open(S+'/keep/bat_00ad%s.cpp'%a).read() for a in ('404c','27d4')}
NBS=[b for b in g.NB if 'nz(' not in b]
E=['if (*o.s) { s = o.s; h = o.h; } else { s = 0; h = o.h; }','s = 0; h = o.h; if (*o.s) s = o.s;','if (!*o.s) { s = 0; } else { s = o.s; } h = o.h;','const char* q = 0; if (*(const u8*)o.s) q = o.s; s = q; h = o.h;','const char* q = 0; if (*(const u8*)o.s != 0) { q = o.s; } h = o.h; s = q;','s = *(const u8*)o.s ? o.s : 0; h = o.h;','u32 q = 0; if (*o.s) q = (u32)o.s; s = (const char*)q; h = o.h;','const char* q = 0; if (*o.s != 0) { q = o.s; __asm__(""); } s = q; h = o.h;','const char* q = 0; if (unlikely(*o.s != 0)) q = o.s; s = q; h = o.h;','const char* q = 0; if (likely(*o.s != 0)) q = o.s; s = q; h = o.h;','const char* q = 0; if (o.s[0] != \'\\0\') q = &o.s[0]; h = o.h; s = q;','s = (o.s && *o.s) ? o.s : 0; h = o.h;','*this = o; if (*o.s == 0) s = 0;','Nm n(o); if (!*n.s) n.s = 0; s = n.s; h = n.h;']
U=['s = u.a; h = u.b;']
L=[];I=[]
for a in base:
  L=[];I=[]
  b=re.sub(r'o->nm(\.set\(.*?\)| = s->nm); (?=o|r)','NMCALL ',base[a],count=1)
  for nb in NBS+E:
   for sg in ('Nm& operator=(const Nm& o) { %s return *this; }','void set(const Nm& o) { %s }','static inline Nm mk(const Nm& o) { Nm r; %s return r; }','Nm() {} Nm(const Nm& o) { %s }'):
    x=nb; c='o->nm = s->nm; '
    if 'set' in sg: c='o->nm.set(s->nm); '
    if ' mk' in sg: x=re.sub(r'(?<![\w.])(s|h) =',r'r.\1 =',nb); c='o->nm = Nm::mk(s->nm); '
    if '() {}' in sg:
        if 'Nm n' in nb: continue
        c='Nm nn(s->nm); o->nm = nn; '
    if '*this = o' in nb and 'operator' in sg: continue
    s=re.sub(r'struct Nm \{.*\n',lambda m:'struct Nm { const char* s; u32 h; %s };\n'%(sg%x),b,count=1)
    for pos in range(3):
      s2=s.replace('NMCALL ',c)
      if pos==1: s2=s.replace('NMCALL ','').replace('V v; v = s->v; ','V v; v = s->v; '+c) 
      if pos==2: s2=s.replace('NMCALL ','').replace('return fn_00ad2178(t, o)',c+'return fn_00ad2178(t, o)')
      L.append(s2); I.append((nb,sg[:20],pos))
  r,o=bat.sweep_('00ad'+a,L,700)
  for i in o[:4]: print(r[i],I[i])
