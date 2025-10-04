import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as pt
df=pd.read_csv("C:\\Users\\USER\\Downloads\\Titanic Dataset.csv")
ncat=['Name','Ticket', 'Cabin']
ocat=['Embarked', 'Gender']
print(df['Gender'].value_counts())
gcat=['female', 'male']
df['Gender']=pd.Categorical(df['Gender'],gcat,ordered=True)
mind=np.median(df['Gender'].cat.codes)
mgen=gcat[int(mind)]
print(mgen)
print(df['Embarked'].value_counts())
ecat=['S', 'C', 'Q']
df['Embarked']=pd.Categorical(df['Embarked'],ecat,ordered=True)
mind=np.median(df['Embarked'].cat.codes)
egen=ecat[int(mind)]
print(egen)