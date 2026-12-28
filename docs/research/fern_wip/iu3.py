from iu2 import *
s=open(S+'/hp/iu2.cpp').read(); init('00e7ca30',s)
bd=s[s.index('  for (;;)'):s.index('// as')]
b1='cq(out, in, ((At*)in)->nq()); Wa w = *a; At* o = (At*)out; in += ((At*)in)->sz;'; assert b1 in s
B1=['cq(out, in, ((At*)in)->nq()); At* o = (At*)out; in += ((At*)in)->sz; Wa w = *a;','At* o = (At*)out; { const At* i_ = (const At*)in; cq(o, i_, i_->nq()); in += i_->sz; } Wa w = *a;','cq(out, in, ((At*)in)->nq()); At* o = (At*)out; const int z_ = ((At*)in)->sz; Wa w = *a; in += z_;','out_(in, out); Wa w = *a; At* o = (At*)out; in += ((At*)in)->sz;','At* const i_ = (At*)in; cq(out, i_, i_->nq()); Wa w = *a; At* o = (At*)out; in = (char*)i_ + i_->sz;','At* o = (At*)out; { const At* i_ = (const At*)in; cq(o, i_, i_->sz >> 4); in += i_->sz; } Wa w(*a);']
s=s.replace('static inline Ck* nk()','static inline void out_(const char* in, char* out) { cq(out, in, ((const At*)in)->nq()); }\nstatic inline Ck* nk()')
sw=re.search(r'\{ int hs; switch.*?out \+= 16; \}',s).group(0)
gr=re.search(r'\{ ch\.ia\(rd, 1\); rd\+\+; \}',s).group(0); GR=['{ ch.ia(rd++, 1); }','{ rd++; ch.ia(rd - 1, 1); }','{ const int k = rd; rd++; ch.ia(k, 1); }','{ ch.ia(rd, 1); ++rd; }']
i0=re.search(r'if \(in == end\) \{.*?\} \}|if \(in == end\) \{.*?\}',s).group(0); print(i0)
wr='wr++; beg = out = dst->bg();'; assert wr in s; WR=['wr++; beg = dst->bg(); out = beg;','beg = out = dst->bg(); wr++;','wr++; out = dst->bg(); beg = out;']
cw='ch[wr] = dst; if'; CW=['ch.d[wr] = dst; if','ch[wr++] = dst; if']
lp=('for (;;) {','while (true) {')
if __name__=='__main__':
  r=cds('00e7ca30',s,[('b1',b1,B1),('sw',sw,SW+[re.search(r'switch \(o->ty.*?default: break; \}',open(S+'/iu1.py').read()).group(0)]),('gr',gr,GR),('wr',wr,WR),('cw',cw,CW[:1]),('e1',next(x for x in [e1]+E1 if x in s),[x for x in [e1]+E1 if x not in s])],secs=95,out='hp/iu3'); show(r,w=170)
