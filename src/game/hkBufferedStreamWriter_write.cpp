// hkBufferedStreamWriter::write. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
extern "C" { void fn_00c86d2c(void*, const void*, int); void fn_00c86b58(void*, const void*, int); }
struct hkBool { char b; operator bool() const { return b != 0; } };
enum hkResult { OK, FAILED };
enum Whence { SET, CUR, END };
struct hkStreamReader { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual hkBool isOk(); virtual int read(void*, int); };
struct hkStreamWriter { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual int write(const void*, int); virtual void v6(); virtual void v7(); virtual hkResult seek(int, Whence); virtual int tell(); };
struct hkBufferedStreamReader { void* vt; int ref; hkStreamReader* s; char* buf; int cur; int size; int cap; int mark; int limit;
  void prepare() {
    if (mark < 0) { cur = 0; size = 0; }
    else if (cur - mark > limit) { cur = 0; size = 0; mark = -1; limit = -1; }
    else {
      int n = cur - mark; int rem = n % 512; int pad = rem ? 512 - rem : 0;
      fn_00c86b58(buf + pad, buf + mark, n);
      mark = pad; cur = (n / 512 + (rem ? 1 : 0)) * 512; size = cur;
    }
  }
};
struct hkBufferedStreamWriter { void* vt; int ref; hkStreamWriter* s; char* buf; int cur; int cap;
  int flush() {
    if (s) { int done = 0; int n = cur; while (done < n) { int k = s->write(buf + done, n - done); done += k; if (k == 0) return done; } cur = 0; return done; }
    return 0;
  }
};
extern "C" int fn_00ca88e0(hkBufferedStreamWriter* w, const void* mem, int n) {
  int left = n; const char* p = (const char*)mem; int avail = w->cap - w->cur;
  while (left > avail) {
    fn_00c86d2c(w->buf + w->cur, p, avail);
    w->cur += avail;
    int pos = w->cur;
    p += avail; left -= avail;
    if (w->flush() != pos) return n - left;
    avail = w->cap - w->cur;
  }
  fn_00c86d2c(w->buf + w->cur, p, left);
  w->cur += left;
  return n;
}
