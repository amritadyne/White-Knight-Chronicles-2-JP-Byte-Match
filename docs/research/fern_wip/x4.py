import x3; from x3 import *
z0=dict(F["00b18790"]); z=z0['iaw0']; F.clear()
E0=Z['a']; assert E0 in z
G='if (q) { q[0] = 0; o->b.set(q, 1); }'
IN={'a':'char* q = (char*)fn_00b2e4dc(1, 8); if (q) { q[0] = 0; b.set(q, 1); }','b':'char* q = (char*)fn_00b2e4dc(1, 8); if (!q) return; q[0] = 0; b.set(q, 1);','c':'b.emp();','d':'u32 m; char* q = Bf::dp0(m); if (q) b.set(q, m);'}
z=z.replace('void emp() {','static char* dp0(u32& n) { char* q = (char*)fn_00b2e4dc(1, 8); if (!q) return 0; n = 1; q[0] = 0; return q; } void emp() {')
def meth(k,body,call,extra=''): 
  t=z.replace('Ar<Op> a80, a92; };','Ar<Op> a80, a92; %s };'%body).replace(E0,call); return t
for k,v in IN.items():
  A_('00b18790',k+'1',meth(k,'void chk() { if (b.p == 0) { %s } }'%v,'o->chk();'))
  A_('00b18790',k+'2',meth(k,'void chk() { if (b.p) return; %s }'%v,'o->chk();'))
  A_('00b18790',k+'3',meth(k,'bool has() const { return b.p != 0; } void chk() { %s }'%v,'if (!o->has()) o->chk();'))
  A_('00b18790',k+'4',meth(k,'const char* nm() const { return b.p; } void chk() { %s }'%v,'if (o->nm() == 0) o->chk();'))
  A_('00b18790',k+'5',z.replace(E0,'Bf& w = o->b; if (w.p == 0) { %s }'%v.replace('b.','w.')))
  A_('00b18790',k+'6',z.replace(E0,'if (o->b.nul()) { %s }'%v.replace('b.','o->b.')).replace('void emp() {','bool nul() const { return p == 0; } void emp() {'))
if __name__=='__main__': main()
