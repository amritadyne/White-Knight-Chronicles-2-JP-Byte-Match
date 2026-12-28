from iu2 import *
s=open(S+'/hp/iu6.cpp').read(); init('00e7ca30',s)
e0='char* en() { return (char*)this + (m_0 + 16); }'; assert e0 in s
EN=['char* en() { return bg() + m_0; }','char* en() { return (char*)((u32)this + (m_0 + 16)); }','char* en() { return (char*)((int)this + m_0 + 16); }','int nb() const { return m_0 + 16; } char* en() { const int k = nb(); return (char*)this + k; }','char* en() { return &((char*)this)[m_0 + 16]; }','char* en() { return (char*)this + (u32)(m_0 + 16); }','char* en() { char* p = (char*)this; int k = m_0; k += 16; p += k; return p; }']
sg='extern "C" void fn_00e7ca30(Ar<Ck*>& ch, const Wa* a) {'; assert sg in s
SG=['extern "C" void fn_00e7ca30(Ar<Ck*>& c_, const Wa* a) { Ar<Ck*>& ch = c_;','extern "C" void fn_00e7ca30(Ar<Ck*>* const c_, const Wa* a) { Ar<Ck*>& ch = *c_;','extern "C" void fn_00e7ca30(Ar<Ck*>& ch, const Wa& a_) { const Wa* a = &a_;']
rf='rsf(this, k < c2 ? c2 : k, sizeof(T))' ; rm='rs(k < c2 ? c2 : k, sizeof(T))'; cur=rf if rf in s else rm; print(cur)
CR=[x for x in (rf,rm,'{ const int q = k < c2 ? c2 : k; rsf(this, q, sizeof(T)); }') if x!=cur]
i0='Ck* src = ch[0];'; 
rd=['src = ch[rd++];','src = ch.d[rd++];','src = ch[rd]; rd++;']
it=re.search(r'if \(rd >= ch\.n\) break;',s).group(0)
ss='void ss(int k) { rv(k); n = k; }'; assert ss in s
fi=re.search(r'\{ const int k = wr \+ 1; dst->m_0 = out - beg; ch\.ss\(k\); \}|dst->m_0 = out - beg; ch\.ss\(wr \+ 1\);',s).group(0); print(fi)
l1=next(x for x in ('ch[wr] = dst; delete','ch.d[wr] = dst; delete') if x in s); l2=next(x for x in ('ch[wr] = dst; if','ch.d[wr] = dst; if') if x in s)
r=cds('00e7ca30',s,[('en',e0,EN),('sg',sg,SG),('cr',cur,CR),('i0',i0,['Ck* src = ch.d[0];']),('rd',rd[0],rd[1:]),('it',it,['if (rd >= ch.size()) break;','if (!(rd < ch.n)) break;']),('ss',ss,['void ss(int k) { rv(k); this->n = k; } void rv2(int k) { AB* t = this; if (cap() < k) { int c2 = 2 * cap(); rsf(t, k < c2 ? c2 : k, sizeof(T)); } }']),('fi',fi,['dst->m_0 = out - beg; { const int k = wr + 1; ch.rv(k); ch.n = k; }','dst->m_0 = out - beg; ch.ss(wr + 1);','{ const int k = wr + 1; dst->m_0 = out - beg; ch.ss(k); }']),('l1',l1,['ch[wr] = dst; delete' if '.d' in l1 else 'ch.d[wr] = dst; delete']),('l2',l2,['ch[wr] = dst; if' if '.d' in l2 else 'ch.d[wr] = dst; if'])],secs=95,out='hp/iu7'); show(r,w=170); raw(r,n=0,m=30)
