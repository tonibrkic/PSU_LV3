import pandas as pd
import numpy as np

mtcars = pd.read_csv('mtcars.csv')


print("1. 5 automobila s najvećom potrošnjom (najmanje mpg):")
print(mtcars.sort_values(by=['mpg']).head(5)[['car', 'mpg']])


print("\n2. 3 automobila s 8 cilindara s najmanjom potrošnjom:")
print(mtcars[mtcars.cyl == 8].sort_values(by=['mpg']).tail(3)[['car', 'cyl', 'mpg']])


print("\n3. Srednja potrošnja automobila sa 6 cilindara (mpg):")
print(mtcars[mtcars.cyl == 6]['mpg'].mean())


print("\n4. Srednja potrošnja automobila s 4 cilindra, masa 2000-2200 lbs (mpg):")
filtered = mtcars[(mtcars.cyl == 4) & (mtcars.wt >= 2.0) & (mtcars.wt <= 2.2)]
print(filtered['mpg'].mean())


print("\n5. Broj automobila po tipu mjenjača:")
print(f"  Automatski (am=0): {len(mtcars[mtcars.am == 0])}")
print(f"  Ručni     (am=1): {len(mtcars[mtcars.am == 1])}")


print("\n6. Automobili s automatskim mjenjačem i snagom > 100 ks:")
print(len(mtcars[(mtcars.am == 0) & (mtcars.hp > 100)]))


mtcars['wt_kg'] = mtcars['wt'] * 1000 * 0.453592
print("\n7. Masa automobila u kilogramima:")
print(mtcars[['car', 'wt', 'wt_kg']].to_string(index=False))