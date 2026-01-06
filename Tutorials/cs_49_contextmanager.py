# f=open('text.txt','w')
# f.write("Hello")
# f.close()

# with open('text.txt','w') as f:
#     f.write("Hii")
print("Context manager")
class Open_file():
    def __init__(self,dest,mode):
        self.filename=dest
        self.mode=mode

    def __enter__(self):
        self.file=open(self.filename,self.mode)
        return self.file

    def __exit__(self,exc_type,axc_val,traceback):
        self.file.close()


with Open_file('text.txt','w') as f:
    f.write("Testing")

print(f.closed)

print("Context manager using the function")

from contextlib import contextmanager

@contextmanager
def opne_func(file,mode):
    try:
        f=open(file,mode)
        yield f
    finally:    
        f.close()

with opne_func('text.txt','w') as f:
    f.write("Testing using context manger func")

print(f.closed)   

