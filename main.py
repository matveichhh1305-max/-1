#1 задание
import os
s1=os.environ['S1_Zhuravleva']
s2=os.environ['S2_Zhuravleva']
s3=os.environ['S3_Zhuravleva']
print(s1,s2,s3)
#2 задание делал с Журавлевой вариант 2
#исходные данные 50000 и 9 лет 
#проверяет Даниил Кардаш 
from sympy import *
k,T,C,L = symbols('k T C L')
C_ost = 50000
Am_lst=[]
C_ost_lst=[]
for i in range (9):
  Am=(C-L)/T
  C_ost -= Am.subs({C:50000, T:9, L:0})
  Am_lst.append(round(Am.subs({C:50000, T:9, L:0}),2))
  C_ost_lst.append(round(C_ost,2))
print('Am_lst: ', Am_lst) 
print('C_ost_lst: ',C_ost_lst)
#2-й способ 
Aj=0
C_ost=50000
Am_lst_2=[]
C_ost_lst_2=[]
for i in range (9):
  Am= k*1/T*(C-Aj)
  C_ost-= Am.subs({C:50000, T:9, k:2})
  Am_lst_2.append(round(Am.subs({C:50000, T:9, k:2}),2))
  Aj+=Am
  C_ost_lst_2.append(round(C_ost,2))
print ('Am_lst_2: ', Am_lst_2)
print ('C_ost_lst_2: ', C_ost_lst_2)
#Представление в таблице
import pandas as pd
Y= range(1,10)
table1=list(zip(Y,Am_lst,C_ost_lst))
table2=list(zip(Y,Am_lst_2,C_ost_lst_2))
tframe=pd.DataFrame(table1,columns=['Y','Am_lst','C_ost_lst'])
tframe2=pd.DataFrame(table2,columns=['Y','Am_lst_2','C_ost_lst_2'])
print(tframe)
print(tframe2)

#контейнер визуализации 
import numpy as np
import matplotlib.pyplot as plt
plt.figure()#что это означает?  Данная команда создает новую фигуру или холст, на котором будут(будет) отображаться графики(график)-Кардаш Д.Т
plt.plot(tframe['Y'],tframe['C_ost_lst'],label='Am_lst')
plt.savefig('chart7.png')
plt.plot(tframe2['Y'],tframe2['C_ost_lst_2'],label='Am_lst_2')
plt.savefig('chart8.png')
#круговая диаграмма по 1 способу
vals=Am_lst
labels=[str(x) for x in range(1,10)]
explode =(0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1)
fig,ax=plt.subplots()
ax.pie(vals,explode=explode,labels=labels,autopct='%1.1f%%',shadow=True,wedgeprops={'lw':1,'ls':'--','edgecolor': "k"},rotatelabels=True)
ax.axis("equal")
plt.savefig('chart9.png')
#круговая диаграмма по 2 способу
vals=Am_lst_2
labels=[str(x) for x in range(1,10)]
explode =(0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1)#что это означает? Данная команда задает расстояние между секторами диаграммы в виде круга -Кардаш Д.Т
fig,ax=plt.subplots()
ax.pie(vals,explode=explode,labels=labels,autopct='%1.1f%%',shadow=True,wedgeprops={'lw':1,'ls':'--','edgecolor': "k"},rotatelabels=True)
ax.axis("equal")
plt.savefig('chart10.png')

table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tfame = pd.DataFrame(table1, columns=['Y', 'Am_lst'])
tfame2 = pd.DataFrame(table2, columns=['Y', 'Am_lst_2'])
plt.figure()
plt.bar(tfame['Y'], tfame['Am_lst'])#что это означает? Данная команда позволяет создать столбчатую диаграмму или гистаграмму с осями X и Y- Кардаш Д.Т
plt.savefig('chart11.png')
plt.close()
plt.figure()
plt.bar(tfame2['Y'], tfame2['Am_lst_2'])
plt.savefig('chart12.png')
plt.close()

#Код написан корректно. Исходные данные изменены верно, отображение таблиц и графиков корректно. Однако, в визуализации наложились два графика. Также в последних двух гистограммах нет значения "9 " по оси X. Считаю верным поставить 4.5 балла из 5 возможных. Проверил Кардаш Даниил.