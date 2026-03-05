''' Matplotlib 2d array'''
import numpy as np
import matplotlib.pyplot as plt

def plot_2d(data_array):
 x=data_array[0]
 y=data_array[1]

plt.figure(figsize=(10,6))
plt.title('Graph for 2d arrays')
plt.legend()
plt.grid(True)
plt.show()
'''xarray = np.array(range(1,11))
test_array= np.array(array([[1,2,3,4,5,6,7,8,9,10],[101,103,107,109,113,127,131,137,139,149]]))'''

                     
plot_2d(range(1,11),(array([[1,2,3,4,5,6,7,8,9,10],[101,103,107,109,113,127,131,137,139,149]])))
plt.plot(x,y)

##Generator part##
    
