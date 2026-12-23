import p5o; from p5o import *
PO=dict(C); C.clear()
s=PO['00b3970c'][1][1].replace('if (t->tl) t->tl->nx = n; else t->hd = n; t->tl = n;','if (t->tl) { t->tl->nx = n; t->tl = n; } else t->hd = t->tl = n;')
C['00b3970c']=[('a',s),('b',s.replace('bool on; int cv[2];','Ev ev;').replace('struct T {','struct Ev { bool on; int cv[2]; void sg() { if (!on) TRAP; fn_0105b268(cv); } };\nstruct T {').replace('if (!t->on) TRAP; fn_0105b268(t->cv);','t->ev.sg();'))]
s=PN['00d78c20'][0][1].replace('HP_','')
s=s.replace('void push(const T& x)','T& ex1() { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); return d[n++]; } void push(const T& x)')
C['00d78c20']=[(k,s.replace('P p; p.a = a; p.b = b; l.push(p);','P& p = l.ex1(); p.a = a0; p.b = b;').replace('l[i].b == a) fn','a == l[i].b) fn').replace('int a, int b) {',x)) for k,x in (('a','int a0, int b) { int a = a0;'),('b','const int a0, int b) { int a; a = a0;'))]
C['00d76408']=PO['00d76408'][2:3]
s=PO['00db3de8'][2][1]
C['00db3de8']=[('a',s.replace('k.s = cn->get(p->k, buf); k.key = p->k; p->a->go','void* q = cn->get(p->k, buf); k.s = q; k.key = p->k; Ag* a = p->a; a->go')),('b',s.replace('i++, p++','i++').replace('p->','p[i].')),('c',s.replace('i++, p++','i++').replace('{ char buf','{ const E& g = p[i]; char buf').replace('p->','g.')),('d',s.replace('E* p = l.m_data; int n = l.m_size;','int n = l.m_size;').replace('i++, p++','i++').replace('{ char buf','{ const E& g = l[i]; char buf').replace('p->','g.'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
