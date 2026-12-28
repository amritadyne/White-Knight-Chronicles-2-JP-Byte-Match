import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
x=open(S+'/x9_00e512d0.cpp').read(); J=[]
A=x[x.rindex('{ En_00e512d0* a'):]
U='unsigned long long '; E='((En_00e512d0*)(u32)%s)'
for ha in (0,1,2):
  for hb in (0,1):
   for w in ('fn_00e3a318(%s->w, e);','{ unsigned long long hw = (u32)%s->w; fn_00e3a318((Wd_00e512d0*)(u32)hw, e); }','{ Wd_00e512d0* w = %s->w; fn_00e3a318(w, e); }','fn_00e3a318(&*%s->w, e);'):
    for fi in ('fi(%s, e); fi(%s, e);','fi3(%s, e); fi3(%s, e);','{ if (%s->m_516) %s->fc(e); } { if (%s->m_516) %s->fc(e); }'):
     for pq in (('p','q'),('q','p')):
      for o in (0,1):
       a='En_00e512d0* a = m_16;'; b='En_00e512d0* b = m_20;'
       aa='a' if not ha else E%'ha'; bb='b' if not hb else E%'hb'
       ev='Ev_00e512d0 e(0xffff, %s, a, b, this, %s);'%pq
       d1=(U+'ha = (u32)a; ' if ha else '')+(U+'hb = (u32)b; ' if hb else '')
       f=fi%((aa,bb) if fi.count('%s')==2 else (aa,aa,bb,bb))
       t='{ '+(a+' '+b if o==0 else b+' '+a)+' '+(d1+ev if ha!=2 else ev+' '+d1)+' '+(w%aa)+' '+f+' }\n'
       y=x.replace(A,t).replace('\nstruct CM_','\nstatic inline void fi3(En_00e512d0* a, const Ev_00e512d0& e) { unsigned long long h = (u32)a; if (((En_00e512d0*)(u32)h)->m_516) ((En_00e512d0*)(u32)h)->fc(e); }\nstruct CM_',1)
       J.append((y,t))
sy='_ZN11CM_00e512d01rEPvS0_'; R=run('00e512d0',sy,J,HF,2); keep('00e512d0',sy,'hk3',R,J)
x=open(S+'/x9_00dccf04.cpp').read(); A=x[x.rindex('{ const Sh_'):]; J=[]
for g in ('if (m_16) { TWO unsigned long long h = (u32)m_16; ((Ag_00dccf04*)(u32)h)->p(c, b, i, o); }','unsigned long long h = (u32)m_16; if (h) { TWO ((Ag_00dccf04*)(u32)h)->p(c, b, i, o); }','u32 h = (u32)m_16; if (h) { TWO ((Ag_00dccf04*)h)->p(c, b, i, o); }','if (m_16) { TWO u32 h = (u32)m_16; ((Ag_00dccf04*)h)->p(c, b, i, o); }','if (m_16) { u32 h = (u32)m_16; TWO ((Ag_00dccf04*)h)->p(c, b, i, o); }','if (m_16) { TWO Ag_00dccf04* g = m_16; g->p(c, b, i, o); }','if (m_16u) { TWO m_16->p(c, b, i, o); }','if (m_16u) { TWO ((Ag_00dccf04*)m_16u)->p(c, b, i, o); }','if (m_16u != 0) { u32 h = m_16u; TWO ((Ag_00dccf04*)h)->p(c, b, i, o); }','int h = (int)m_16; if (h) { TWO ((Ag_00dccf04*)h)->p(c, b, i, o); }','if (!m_16) return; TWO m_16->p(c, b, i, o);'):
  for sd in ('const Sh_00dccf04* s = a.m_0;','u32 sh = (u32)a.m_0; const Sh_00dccf04* s = (const Sh_00dccf04*)sh;'):
    for fr in ('Cd_00dccf04 c;','Cd_00dccf04 c; void* const* zz = 0;'):
     for two in ('c.m_0 = s->m_24; c.m_4 = 0;','c.m_4 = 0; c.m_0 = s->m_24;'):
      b=sd+' '+fr+' c.m_8 = a.m_8; c.m_12 = &a; c.m_0 = s->m_16; c.m_4 = (u32)-1; m_12->p(c, b, i, o); '+g.replace('TWO',two)
      J.append((x.replace(A,'{ '+b+' }\n').replace('Ag_00dccf04* m_16;','union { Ag_00dccf04* m_16; u32 m_16u; };'),b))
sy='_ZN11BA_00dccf041pERK11Cd_00dccf04S2_RK11In_00dccf04R11Ou_00dccf04'; R=run('00dccf04',sy,J,HF,2); keep('00dccf04',sy,'hk3',R,J)
