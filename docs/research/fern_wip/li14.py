import re
src=open(__import__('os').environ['S']+'/li13.py').read()
a=src.index("TT=["); b=src.index("E=['first"); c=src.index("AD=["); d=src.index("J=[]")
TT=['if (!has(c)) return false; %s return true;','if (c == 0 || !has(c)) return false; %s return true;','if (!has(c) || has(x)) return false; %s return true;','if (has(c) && !has(x)) { %s return true; } return false;','if (has(c)) { %s return true; } return false;','bool k = has(c); if (!k) return false; %s return true;','if (has(x) || !has(c)) return false; %s return true;','if (x == 0 || has(x) || c == 0 || !has(c)) return false; %s return true;']
AD=['if (x == 0) return 0; if (has(x)) return 0; if (last == 0) { @E } else after(last, x); last = x; check(); return 1;',
'if (x == 0 || has(x)) return 0; if (last == 0) { @E } else { if (!after(last, x)) return 1; } last = x; check(); return 1;',
'if (x == 0 || this == x->owner) return 0; if (last == 0) { @E } else after(last, x); last = x; check(); return 1;',
'if (x == 0 || has(x)) return 0; if (last != 0) after(last, x); else { @E } last = x; check(); return 1;',
'if (x != 0 && !has(x)) { if (last == 0) { @E } else after(last, x); last = x; check(); return 1; } return 0;']
src=src[:a]+'TT=%r\n'%TT+src[b:c]+'AD=%r\n'%AD+src[d:]
H=['bool has(T* n) const { return n != 0 && n->owner == this; }','bool has(T* n) const { return n->owner == this; }','bool has(T* n) const { return this == n->owner; }','bool has(T* n) const { if (n == 0) return false; return n->owner == this; }','bool has(T* n) const { return n && this == n->owner; }','bool has(T* n) const { if (n != 0 && n->owner == this) return true; return false; }','bool has(T* n) { if (n->owner == this) return true; return false; }','int has(T* n) { return n->owner == this ? 1 : 0; }','bool has(T* n) const { return n ? n->owner == this : false; }','List* ow(T* n) { return n ? n->owner : 0; } bool has(T* n) { return ow(n) == this; }']
src=src.replace("for (a,t),(b,d),ins,rt in itertools.product(enumerate(TT)","H=%r\nfor (h,hh),(a,t),(b,d),ins,rt in itertools.product(enumerate(H),enumerate(TT)"%H).replace("(INS,INS2),('int','bool')","(INS,),('int',)").replace("z=s[:i]+'","z=s[:i]+'    '+hh+'\\n").replace("J.append(((a,","J.append(((h,a,").replace('/li13.cpp','/li14.cpp')
exec(src)
