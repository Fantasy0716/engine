import numpy as np
import pandas as pd

# create a dataframe
df = pd.DataFrame(np.random.randn(5, 3), columns=['A', 'B', 'C'])

# print the dataframe
print(df)