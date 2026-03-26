import matplotlib.pyplot as plt

import numpy as np 

kohli = [0, 0, 500, 800, 1100, 1300, 1500, 1800, 1900, 2100]
sehwag = [0, 300, 800, 1200, 1500, 1700, 1600, 1400, 1000, 0]
runs =  [500, 700, 1100, 1500, 1800, 1200, 1700, 1300, 900, 1500]
years = [1990, 1992, 1994, 1996, 1998, 2000, 2003, 2005, 2007, 2010]

# plt.plot(years , kohli , color = "magenta" , linestyle= "--", marker = "d" , linewidth = 2 , label = "Kohli")
# plt.plot(years , sehwag , color = "green" , linestyle= ":", marker = "o" , label = "Sehwag")
# plt.plot(years , runs , color = "red" , linestyle= ":", marker = "s" , label = "Tendulkar")
# plt.tight_layout()
# plt.legend()
# plt.show()

# with plt.xkcd():
#     plt.plot(years , kohli , color = "magenta" , linestyle= "--", marker = "d" , linewidth = 2 , label = "Kohli")
# plt.plot(years , sehwag , color = "green" , linestyle= ":", marker = "o" , label = "Sehwag")
# plt.plot(years , runs , color = "red" , linestyle= ":", marker = "s" , label = "Tendulkar")
# plt.tight_layout()
# plt.grid(True)
# plt.legend()
# plt.show()

for i in range(3):
    plt.plot(np.random.rand(100) , linewidth = 1)

plt.title("Too much data can be confusing! ")
plt.grid(True)
plt.tight_layout()
plt.show()