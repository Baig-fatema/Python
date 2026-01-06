print("Hybrid inheritance: ")
class A:
    pass
class B(A):  #single
    pass

class C(A):  
    pass

class D(B,C):  #multiple inheritance
    pass

print("Hirarchical Inheritance: multiple class are derived from the single base class is known as the hirarchical inheritance")
        #        CEO
        #         |
        #    ------------
        #    |    |      |
        #    manager  hr   employee
class Base:
    pass
class D1(Base):
    pass
class D2(Base) :
    pass
