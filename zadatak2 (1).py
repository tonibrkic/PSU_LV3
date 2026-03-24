import pandas as pd
import matplotlib.pyplot as plt

mtcars = pd.read_csv('mtcars.csv')


cyl4 = mtcars[mtcars['cyl'] == 4]['mpg'].mean()
cyl6 = mtcars[mtcars['cyl'] == 6]['mpg'].mean()
cyl8 = mtcars[mtcars['cyl'] == 8]['mpg'].mean()

plt.figure(1)
plt.bar(['4 cilindra', '6 cilindara', '8 cilindara'], [cyl4, cyl6, cyl8])
plt.title('Srednja potrosnja po broju cilindara')
plt.xlabel('Broj cilindara')
plt.ylabel('Potrosnja (mpg)')


tezina4 = mtcars[mtcars['cyl'] == 4]['wt']
tezina6 = mtcars[mtcars['cyl'] == 6]['wt']
tezina8 = mtcars[mtcars['cyl'] == 8]['wt']

plt.figure(2)
plt.boxplot([tezina4, tezina6, tezina8], labels=['4 cilindra', '6 cilindara', '8 cilindara'])
plt.title('Distribucija tezine po broju cilindara')
plt.xlabel('Broj cilindara')
plt.ylabel('Tezina (x1000 lbs)')


automatski = mtcars[mtcars['am'] == 0]['mpg']
rucni      = mtcars[mtcars['am'] == 1]['mpg']

plt.figure(3)
plt.boxplot([automatski, rucni], labels=['Automatski', 'Rucni'])
plt.title('Potrosnja: automatski vs rucni mjenjac')
plt.xlabel('Vrsta mjenjaca')
plt.ylabel('Potrosnja (mpg)')


auto = mtcars[mtcars['am'] == 0]
rucn = mtcars[mtcars['am'] == 1]

plt.figure(4)
plt.scatter(auto['hp'], auto['qsec'], label='Automatski')
plt.scatter(rucn['hp'], rucn['qsec'], label='Rucni')
plt.title('Ubrzanje vs Snaga po vrsti mjenjaca')
plt.xlabel('Snaga (hp)')
plt.ylabel('Ubrzanje - 1/4 milje (qsec)')
plt.legend()

plt.show()
