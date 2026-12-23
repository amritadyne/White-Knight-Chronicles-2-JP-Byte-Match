import n3; from n3 import *
o={l:s for l,s in F['00af887c']}; F.clear()
V=[]
for k in ('sF20','sF21','sF50','sA20','sA21','sA22'):
    s=o[k]
    for n,t in (('',s),('i',s.replace('u32 i = 0; i < d->n','int i = 0; i < d->n')),
      ('c',s.replace('u32 i = 0; i < d->n','int i = 0; i < d->n').replace('T& operator[](u32 i)','T& operator[](int i)')),
      ('t',s.replace('Ds& o = a[i];','Ds& o = t->a[i];').replace('Pn<Ds>& a = t->a; ','')),
      ('d',s.replace('Ds& o = a[i];','Ds& o = z[i];').replace('Pn<Ds>& a = t->a;','Pn<Ds>& a = t->a; Ds* z = &a[0];')),
      ('x',s.replace('d->s[i]','x[i]').replace('Pn<Ds>& a = t->a;','Pn<Ds>& a = t->a; const Sr* x = d->s;')),
      ('l',s.replace('for (u32 i = 0; i < d->n;','u32 i; for (i = 0; i < d->n;')),
      ('g',s.replace('struct Dc { char x[68]; u32 n; Sr s[1]; };','struct Dc { char x[68]; u32 n; Sr s[1]; Sr& at(u32 i) { return s[i]; } u32 cnt() const { return n; } };').replace('d->s[i]','d->at(i)').replace('i < d->n','i < d->cnt()')),
      ('W',re.sub(r'for \(u32 i = 0; i < d->n; i\+\+(, s\+\+)?\) \{(.*) \} t->tot',r'u32 i = 0; if (d->n) do {\2 i++\1; } while (i < d->n); t->tot',s))):
        if n and t==s: continue
        F.setdefault('00af887c',[]).append((k+n,t))
if __name__=='__main__': main()
