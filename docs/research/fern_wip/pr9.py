exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
s=rd(0x479824); X=lambda t: t
for old in ('Rec* r = &M->recs[M->cur]; r->a = fn_00041bd0(&a[0]); r->b = fn_00041b4c(&a[1]);','Rec* r = &M->recs[M->cur]; r->a = fn_00041bd0(a); r->b = fn_00041b4c(&a[1]);'):
    if old in s:
        al(0x479824,old,['Rec* r = &M->recs[M->cur]; Value* b = &a[1]; r->a = fn_00041bd0(a); r->b = fn_00041b4c(b);','Rec* r = &M->recs[M->cur]; r->a = fn_00041bd0(a++); r->b = fn_00041b4c(a--);','Rec* r = &M->recs[M->cur]; Value* b = a; r->a = fn_00041bd0(b++); r->b = fn_00041b4c(b);','Rec* r = &M->recs[M->cur]; Value* b = a; r->a = fn_00041bd0(b++); r->b = fn_00041b4c(b++);'])
