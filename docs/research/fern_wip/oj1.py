import bat,re,os,itertools,pad,random
S=os.environ['S']; P3='const char*'
L0=[]
for ft in (P3,'u32'):
 for qt in (P3,'u32','int'):
  for ct in ('char','u8'):
   for pt in (None,P3,'u32'):
    src='o.s' if pt is None else 'p'
    pre='' if pt is None else '%s p = (%s)o.s; '%(pt,pt)
    dr='*(const %s*)%s'%(ct,src)
    for body in ('Q q = 0; if (D) q = (Q)S; s = (F)q; H','Q q = 0; H if (D) q = (Q)S; s = (F)q;','Q q = (Q)S; if (!D) q = 0; s = (F)q; H','Q q; if (D) q = (Q)S; else q = 0; s = (F)q; H','Q q; if (!D) q = 0; else q = (Q)S; s = (F)q; H','s = D ? (F)S : 0; H','s = (F)(D ? (Q)S : 0); H','Q q = 0; if (D != 0) { q = (Q)S; } H s = (F)q;','H s = D ? (F)S : 0;','s = 0; if (D) s = (F)S; H'):
     L0.append((ft,pre+body.replace('Q',qt).replace('D',dr).replace('(F)','(%s)'%ft).replace('S',src).replace('H','h = o.h;')))
L0=list(dict.fromkeys(L0)); print(len(L0))
WR=['Nm& operator=(const Nm& o) { %s return *this; }','void set(const Nm& o) { %s }','Nm() {} Nm(const Nm& o) { %s }']
for a in ('404c','27d4'):
  base=open(S+'/keep/bat_00ad%s.cpp'%a).read(); b=re.sub(r'o->nm(\.set\(.*?\)| = s->nm); (?=o|r)','NMCALL ',base,count=1)
  L=[];I=[]
  for ft,bd in L0:
   for wi,w in enumerate(WR):
    s=re.sub(r'struct Nm \{.*\n',lambda m:'struct Nm { %s s; u32 h; %s };\n'%(ft,w%bd),b,count=1)
    if wi==2: s=s.replace('struct S_ {','struct Nm;\nstruct S_ {')
    c=['o->nm = s->nm; ','o->nm.set(s->nm); ','Nm nn(s->nm); o->nm.s = nn.s; o->nm.h = nn.h; '][wi]
    for pos in range(2):
      L.append(s.replace('NMCALL ',c) if pos==0 else s.replace('NMCALL ','').replace('return fn_00ad2178(t, o)',c+'return fn_00ad2178(t, o)')); I.append((ft,bd,w[:12],pos))
  r,o=bat.sweep_('00ad'+a,L,900)
  for i in o[:3]: print(r[i],I[i])
  open(S+'/keep/oj_%s.cpp'%a,'w').write(L[o[0]])
