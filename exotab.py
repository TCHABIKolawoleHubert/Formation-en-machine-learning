# import numpy as np
# # # def init(m, n):
# # #     X = np.random.randint(0,50, (m,n))
# # #     Y = np.ones((m,1), dtype = int)
# # #     X = np.concatenate((X, Y), axis = 1)
# # #     return X

# # # print(init(8,4))

# # # matrix = init(8,4)

# # # print(matrix[5,2])

# # # matrix[5,2] = 200

# # # print(matrix[5,2])

# # # print(matrix)

# # # print("------------------------------------------")

# # # Metric = np.zeros((5,5), dtype = int)
# # # metric = Metric[:,-1] = 1
# # # print(Metric)

# # # print("------------------------------------------")


# # # Metric = np.zeros((5,5), dtype = int)
# # # metric = Metric[:,-3] = 1
# # # print(Metric)

# # # print("------------------------------------------")

# # # x = Metric

# # # metric = x[2,:] = 1

# # # print(x)

# # # print("------------------------------------------")


# # # Metric = np.zeros((5,5), dtype = int)
# # # metric = Metric[2,:] = 1
# # # print(Metric)

# # # print("------------------------------------------")

# # # a = Metric
# # # metric = a[1,:] = 1
# # # print(a)

# # # print("------------------------------------------")

# # # b = Metric
# # # metric = b[:,-1] = 0
# # # print(b)

# # # print("------------------------------------------")

# # # c = Metric
# # # metric = c[:,0] = 0
# # # print(c)

# # # print("------------------------------------------")


# # # Metric = np.zeros((5,5), dtype = int)
# # # metric = Metric[-1,:] = 1
# # # print(Metric)

# # # print("------------------------------------------")

# # # d = Metric
# # # metric = d[-2,:] = 1
# # # print(d)

# # # print("------------------------------------------")

# # # e = Metric
# # # metric = e[:,-1] = 0
# # # print(e)

# # # print("------------------------------------------")

# # # f = Metric
# # # metric = f[:,0] = 0
# # # print(f)




# # # print("------------------------------------------")


# # # Metric = np.zeros((5,5), dtype = int)
# # # metric = Metric[:,-3] = 1
# # # print(Metric)

# # # print("------------------------------------------")
# # # print("------------------------------------------")



# # # f = Metric
# # # metric = f[2,3] = 25
# # # print(f)

# # np.random.seed(1)
# # Matrix = np.random.randint(0,50, (5,4))
# # print(Matrix)
# # print("------------------------------------------")
# # print(Matrix.sum())



# # print("Le produit de la matrice est:")
# # print(Matrix.prod())



# # print("La somme de la matrice est:")
# # print(Matrix.sum(axis=0))


# # print("La somme de l'avant dernière de la matrice est:")
# # print(Matrix[:,-2].sum())


# # print("Le produit de l'avant dernière de la matrice est:")
# # print(Matrix[:,-2].prod())


# # print("Le maximum de la matrice est:")
# # print(Matrix.max())

# # print("Le minimum de la matrice est:")
# # print(Matrix.min())


# # print("Le minimum de la ligne 3 est :")
# # print(Matrix[2,:].min())


# # print("La moyenne de la colonne 2 est:")
# # print(Matrix[:,2].mean())

# # print("La moyenne de la matrice est:")
# # print(Matrix.mean())

# # print("La variance de la matrice est:")
# # print(Matrix.var())

# # print("L'écart-type de la matrice est:")
# # print(Matrix.std())

# print("------------------------------------------")

# Metric = np.zeros((5,5), dtype = int)
# metric = Metric[:,-3] = 1
# print(Metric)

# print("------------------------------------------")

# Metric = np.zeros((5,5), dtype = int)
# metric = Metric[-1,-1] = 1
# print(Metric)
# print("------------------------------------------")

import numpy as np
import matplotlib.pyplot as plt

# z = np.linspace(0,10,50)
# zc = z**2
# ze = np.exp(z)
# plt.plot(z,zc, c = 'b', ls=':')
# plt.show()
# plt.scatter(z,ze)
# plt.show()


import math


# def f1(x) :
#     return x**2
# x1 = np.linspace(1,10,50)
# y1 = x1**2

# # def f2(x) :
# #     return 1/x 
# # x2 = np.linspace(1,15,25)
# # y2 = x2**2
# plt.plot(x1, y1, linewidth=3, color='b')
# #plt.plot(x2, y2, linewidth=3, color='red')
# plt.grid()
# plt.title('Tracé de fonctions')
# plt.show()   #affiche la figure à l'écran

# # plt.legend(['f1(x)'])
# # plt.xlabel('x')
# # plt.ylabel('y')
# # plt.title('Tracé de fonctions')
# # plt.axis([0,10,0,10])   # [xmin,xmax,ymin,ymax]
# # plt.show()    
print("-----------------------------------------------------------------") 
# data = np.linspace(-1, 1, 10)
# plt.figure()
# plt.plot(data, data**2, c = 'r', label = 'Valeur quadratique')
# plt.plot(data, data**3, c = 'y', label = 'Valeur cubique')
# plt.xlabel('Axes des abscisses')
# plt.ylabel('Axes des ordonnées')
# plt.title('Hubert Graphique')
# plt.legend()
# plt.grid()
# plt.show()

x = np.linspace(0,20,50)
y = np.exp(x)

plt.figure(figsize = (8,4))
plt.subplot(2,1,1)
plt.plot(x,y, c = 'red', ls = ':', lw = 3, label = 'Data x')

plt.subplot(2,1,2)
plt.plot(x,y*0.1, c = 'b', ls = ':', lw = 3, label = 'Data x')

plt.title('Titre du graphique')
plt.xlabel('Axes des abscisses')
plt.ylabel('Axes des ordonnées')

plt.legend()

plt.show()

print("-----------------------------------------------------------------") 

data = np.random.randn(1000)
plt.hist(data,color = 'b', bins = 30)
plt.title('Histogramme')
plt.xlabel('Value')
plt.ylabel('Fréquences')
plt.show()

print("-----------------------------------------------------------------") 

cours = ['Python', 'JS', 'CSS', 'Java']
sizes = [40,30,10,20]
colors = ['gold', 'skyblue', 'red', 'lime']
plt.pie(sizes, labels = cours, colors = colors)
plt.show()