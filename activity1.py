import pandas as pd
import numpy as np

exam_data = {
    'name' : ['Arman', 'Baezid', 'Ehab', 'Rasel', 'Abid', 'Imroz', 'Chandan', 'Surjo', 'Sujoy', 'Tazim'],
    'score' : [15, 13.5, 11, np.nan, 10.5, 9, np.nan, 11.5, 6.5, 13],
    'attempts' : [1, 3, 2, 0, 3, 2, 1, 2, 3, 1],
    'qualify' : ['y','y','y','n','y','n','n','y','n','y']
}
labels = ['a','b','c','d','e','f','g','h','i','j']

df = pd.DataFrame(exam_data, index=labels)
print("\nSummary of the basic information about this DataFrame and its data:\n")
print(df.info())