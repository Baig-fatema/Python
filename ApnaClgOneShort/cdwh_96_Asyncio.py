import time
import asyncio
print("Async IO in python: ")
async def functime1():
    time.sleep(3)
    print("function 1")
async def functime2():
    time.sleep(3)
    print("function 2")
async def functime3():
    time.sleep(3)
    print("function 3")
async def start():
    # await functime1()
    # await functime2()
    # await functime3()
    l= await  asyncio.gather( functime1(),
    functime2(),
    functime3())
    print(l)    

print("concurrent Execution")
asyncio.run(start())

