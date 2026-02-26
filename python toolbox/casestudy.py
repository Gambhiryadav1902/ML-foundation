import numpy as np
electricity=np.array([400, 650, 490, 498 ,239 ,549 ,548, 342, 567, 398, 389 ,349, 459, 320, 549, 640, 139, 430 ,349, 549, 620, 489, 430, 200,120,320,430,230]).reshape(4,7)
print(electricity.shape)
print(electricity.ndim)
high = electricity[electricity > 550]

print("Values greater than 550:", high)
print("Units:", 550/5)
