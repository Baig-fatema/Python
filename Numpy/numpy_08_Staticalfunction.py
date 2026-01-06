import numpy as np
import statistics as stat
print("Statistical functions in Arrays: ")
baked_food=[200,300,150,130,200,280]
a=np.array(baked_food)
print(a)
print("Mean:",np.mean(baked_food)) 
print("Median:",np.median(baked_food))

print(stat.mode(baked_food)) #mod most frequently re ocuuring
print(np.std(baked_food)) #standard deviation
print(np.var(baked_food)) #variance
