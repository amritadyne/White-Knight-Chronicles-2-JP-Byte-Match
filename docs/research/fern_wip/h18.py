from h17 import *
w=ap(c0_,HK['r'],F['0'])
i=w.index('template <> struct Tr<signed char>'); j=w.index('template <> inline Bs<u16>::Bs()')
GB_='struct Gb { char al; union { char b[16]; char* p; } u; u32 m_n, m_r; const char* my() const { return 16 <= m_r ? u.p : u.b; } const char* mz() { return m_r < 16 ? u.b : u.p; } const char* cstr() const { return my(); }\n  void eos(u32 n) { Bs<char>::as(((16 <= m_r) ? u.p : u.b)[m_n = n], char()); } void tidy(bool, u32) { if (16 <= m_r) fn_00bada68(u.p); m_r = 15; eos(0); } };\n'
w2=(w[:i]+w[j:]) if i<j else w[:j]+w[j:i]+w[w.index('\n',w.index('template <> inline Bs<signed char>::~Bs()'))+1:]
w2=w2.replace('Bs<signed char>','Gb').replace('Tr<signed char>::tidy(&s','Tr<char>::tidy((Bs<char>*)&s').replace('const signed char* q','const char* q')
assert GDS.replace('Bs<signed char>','Gb')[:10] in w2
k=w2.index('void lock_(int'); w2=w2[:k]+GB_+w2[k:]
if __name__=='__main__':
  open('build/try/x_gw.cpp','w').write(w2)
  X=[(w2,'0'),(w2.replace('q = g.my()','q = g.mz()'),'mz'),(w2.replace('gs.at(gi) > *q','*q < gs.at(gi)'),'lt'),(w2.replace('gs.at(gi) > *q','*q < gs.at(gi)').replace('q = g.my()','q = g.cstr()'),'ltc')]
  ev(X,out='gw18'); raw(open(S+'/gw18.cpp').read(),m=100)
