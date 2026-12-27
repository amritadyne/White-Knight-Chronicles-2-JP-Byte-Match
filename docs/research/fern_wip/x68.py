from alt2 import R

R('00d15d30',[('a.pushBack(h)',['a.pb(h)']),
 ('struct Rh {',['template <class T> struct Aq : hkArray<T> { void pb(const T& t) { %s } }; struct Rh {'%x for x in ('if (this->m_size == (this->m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); this->m_data[this->m_size++] = t;','if (this->m_size == (this->m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); const int n = this->m_size; this->m_data[n] = t; this->m_size = n + 1;','if (this->m_size == (this->m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); new (&this->m_data[this->m_size]) T(t); this->m_size++;','if (this->m_size == (this->m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T* p = this->m_data + this->m_size++; *p = t;')]),
 ('hkArray<Rh*>',['Aq<Rh*>']),
 ('virtual ~hkResourceMap() {}',['virtual ~hkResourceMap() {} hkResourceMap() {}'])],sym='._ZN22hkContainerResourceMapC2EP2Rc',show=1500)
