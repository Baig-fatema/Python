import numpy as np
print("Aggregate Functions on Array: ")
arr=np.array([1,2,3,4,5,6])
print(np.sum(arr))
print(np.min(arr))
print(np.max(arr))
print(np.size(arr))
print(np.mean(arr))
print(np.cumsum(arr)," Cumulative sum: ")
print("Cumulative product of a: ",np.cumprod(arr))

a=[100,150,199,200,250,130]
b=[10,50,10,40,30,10]
price=np.array(a)
quan=np.array(b)
print(price)
print(quan)

print(np.cumprod([price,quan],axis=0),"Total price") #quant * pricw
c=np.cumprod([price,quan],axis=0)
print(c[1].sum(),"Total price") #quant * pricw



