import sys,os,itertools,re
import nh2; from nh2 import *
F.clear()
from mam import main
P=[]
HD='extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }\ninline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nstruct Df { u32 z[20]; }; extern const Df df0 __asm__("lbl_df"); struct Gz { u32 z[5]; u32 w20; }; extern Gz G __asm__("lbl_G"); extern u32 h0 __asm__("lbl_h0");\n'
for ob in ('struct O { Df d; u32 tab[7]; u32 list[8]; u32 w140, n, w148; inline O() : CT { } inline void init(u32 a, u32 i) { INI } };',):
 for ct in ('w140(0), w148(0)',):
  for ini in ('w140 = a; w148 = i; rs(); fn_00bc8580(&d, &df0, 80);','w140 = a; w148 = i; fn_00bc80a0(tab, 255, 28); n = 1; fn_00bc8580(&d, &df0, 80);','w140 = a; w148 = i; n = 1; fn_00bc80a0(tab, 255, 28); fn_00bc8580(this, &df0, 80);','w140 = a; w148 = i; n = 1; fn_00bc80a0(tab, 255, 28); d = df0;'):
   for lp in ('for (u32 i = 0; i < 8; i++) o[i].init(w0, i);','for (int i = 0; i < 8; i++) o[i].init(w0, i);','for (u32 i = 0; i < 8; i++) { O& q = o[i]; q.init(w0, i); }','O* q = o; for (u32 i = 0; i < 8; i++, q++) q->init(w0, i);','for (u32 i = 0; i < 8; i++) { O* q = &o[i]; q->w140 = w0; q->w148 = i; q->n = 1; fn_00bc80a0(q->tab, 255, 28); fn_00bc8580(q, &df0, 80); }'):
    for g in ('G.w20 = h0;','u32 h = h0; G.w20 = h;',''):
     for en in ('n = 1; fn_00bc80a0(tab, 255, 32);',):
      for wh in (0,1,2):
       h='struct H { u32 w0; O o[8]; u32 tab[8]; u32 list[9]; u32 n; inline H(u32 x) W0{ BODY } };\n'
       b=g+' '+lp+' '+en
       if wh==1: b='w0 = x; '+b
       if wh==2: b='w0 = x; '+lp+' '+en+' '+g if g else b
       P.append(SA+HD+ob.replace('CT',ct).replace('INI',ini.replace('rs();','n = 1; fn_00bc80a0(tab, 255, 28);'))+'\n'+h.replace('W0',': w0(x) ' if wh==0 else '').replace('BODY',b)+'H::H'.replace('H::H','')+'void f(void* h, u32 x) { new (h) H(x); }')
       P.append(P[-1].replace('inline H(u32 x)','H(u32 x)').replace('inline','inline')) if 0 else None
P=[p for p in P if p]
C('00b84464','Pvj',*P)
P2=[re.sub(r'inline H\(u32 x\)( : w0\(x\) )?\{(.*?) \} \};\n',lambda m:'H(u32 x); };\nH::H(u32 x)%s{%s }\n'%(m.group(1) or ' ',m.group(2)),p,flags=re.S).replace('void f(void* h, u32 x) { new (h) H(x); }','') for p in P]
i=len(F['00b84464'])
C('00b84464','X',*P2)
F['00b84464'][i:]=[(l,re.sub(r'// as \S+','// as ._ZN1HC1Ej',s)) for l,s in F['00b84464'][i:]]
if __name__=='__main__': main()
