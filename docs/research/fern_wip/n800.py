"time_get<char>::do_get_date 0104cc04"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); import n774; from n774 import *; 
AN='0104cc04'; SN='_ZNK11Tg_0104cc0411do_get_dateE11Ii_0104cc04S0_PvPiS2_'
ITC=n774.IT2.replace('static int ti(const E& c) { return c; }','static int ti(const E& c) { return (unsigned char)c; }')
GI='''  int getint(Ii_A& f, Ii_A& l, int lo, int hi, int& v) const __asm__("fn_0104beb8");
'''
def mk5(wr=1,dg=0,sep=0,f=lambda t:t,itc=ITC,E='char',gi=GI,pre='',cls='',c=lambda s:"'%s'"%s,AN=AN,SN=SN):
  g=lambda n: ('get_%s(f, l, io, st, t)' if wr else 'do_get_%s(f, l, io, st, t)')%n
  D={0:"%s <= *f && *f <= %s"%(c('0'),c('9')),1:"!(*f < %s || %s < *f)"%(c('0'),c('9')),2:"dig(*f)"}[dg]
  SP='for (; *f == %s; ++f) ;'%c(' ')
  sepc='*f == %s || *f == %s || *f == %s'%(c(':'),c(','),c('/'))
  SE={0:'if (*st == 0) { %s if (%s) ++f; %s }'%(SP,sepc,SP),1:'if (*st == 0) { while (*f == %s) ++f; if (%s) { ++f; %s } }'%(c(' '),sepc,SP),2:'if (*st == 0) { while (*f == %s) ++f; if (%s) ++f; while (*f == %s) ++f; }'%(c(' '),sepc,c(' '))}[sep]
  MO='{ { Uo_A o; o.i = getint(f, l, 1, 12, t[4]); *st |= o.u; } --t[4]; }'; MD='{ Uo_A o; o.i = getint(f, l, 1, 31, t[3]); *st |= o.u; }'
  t='#include "wkc2.h"\ntypedef %s E;\n'%E+pre+itc+'''union Uo_A { int i; u32 u; };
struct Tg_A { %s
  virtual ~Tg_A(); virtual int do_date_order() const; virtual Ii_A do_get_time(Ii_A f, Ii_A l, void* io, int* st, int* t) const; virtual Ii_A do_get_date(Ii_A f, Ii_A l, void* io, int* st, int* t) const;
  virtual Ii_A do_get_weekday(Ii_A f, Ii_A l, void* io, int* st, int* t) const; virtual Ii_A do_get_monthname(Ii_A f, Ii_A l, void* io, int* st, int* t) const; virtual Ii_A do_get_year(Ii_A f, Ii_A l, void* io, int* st, int* t) const;
  int date_order() const { return do_date_order(); }
  Ii_A get_monthname(Ii_A f, Ii_A l, void* io, int* st, int* t) const { return do_get_monthname(f, l, io, st, t); }
  Ii_A get_year(Ii_A f, Ii_A l, void* io, int* st, int* t) const { return do_get_year(f, l, io, st, t); }
'''%cls+gi+'''};
Ii_A Tg_A::do_get_date(Ii_A f, Ii_A l, void* io, int* st, int* t) const {
  int o = date_order();
  if (o == 0) o = 2;
  if (%s) {
    if (o == 2) %s
    else if (o == 1) %s
    else f = %s;
  } else { f = %s; o = 2; }
  %s
  if (*st != 0) ;
  else if (%s) {
    if (o == 1 || o == 3) %s
    else %s
  } else if (o == 2) *st |= 2;
  else { f = %s; if (o == 4) o = 3; }
  %s
  if (*st != 0) ;
  else if (%s) {
    if (o == 4) %s
    else if (o == 3) %s
    else f = %s;
  } else if (o == 4) f = %s;
  else *st |= 2;
  if (f.eq(l)) *st |= 1;
  return f;
}
'''%(D,MO,MD,g('year'),g('monthname'),SE,D,MO,MD,g('monthname'),SE,D,MO,MD,g('year'),g('monthname'))+'// as .%s %s\n'%(SN,AN)
  return f(t).replace('_A','_'+AN)
def sc(J,A=AN,Y=SN,out=None):
  r=shape(A,Y,J,['-O2']); print([x[:2] for x in r][:12],r[-1][:2]); open(out or S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0]); return r
if __name__=='__main__':
  sc([(mk5(w,d,s),'%d%d%d'%(w,d,s)) for w in (0,1) for d in (0,1) for s in (0,1,2)])
