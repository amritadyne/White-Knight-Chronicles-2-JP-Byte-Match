from gt import *
t=open(S+'/gm/best_00dcd51c.txt').read()
A='in.d->make(n, b, in, t->mgr)'; assert A in t
F='extern "C" void fn_00dcd51c'
G2='static inline hkpCollisionAgent* gn(const hkpCdBody& a, const hkpCdBody& b, const LInput& in, Mgr* m) { return in.d->make(a, b, in, m); }\n'
O=[t.replace(F,G2+F).replace(A,'gn(n, b, in, t->mgr)')]
O+=[t.replace('if (!t->child) t->child = '+A,'if (!t->child) { %s }'%x) for x in ['Mgr* m = t->mgr; t->child = in.d->make(n, b, in, m);','hkpCollisionDispatcher* d = in.d; t->child = d->make(n, b, in, t->mgr);','hkpCollisionDispatcher* d = in.d; Mgr* m = t->mgr; t->child = d->make(n, b, in, m);','Mgr* m = t->mgr; hkpCollisionDispatcher* d = in.d; t->child = d->make(n, b, in, m);']]
O+=[t.replace('int ta = a.shape->type; int tb = b.shape->type; int k;',x) for x in ['int tb = b.shape->type; int ta = a.shape->type; int k;','int k; const int ta = a.shape->type; const int tb = b.shape->type;']]
O+=[t.replace('if (in.pred) k = predTypes[ta][tb]; else k = types[ta][tb];',x) for x in ['if (in.pred == 0) k = types[ta][tb]; else k = predTypes[ta][tb];','k = in.pred ? predTypes[ta][tb] : types[ta][tb];']]
V('00dcd51c',O,show=1200)
