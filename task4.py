import pandas as pd

def task4(subjects:pd.DataFrame):

    duplicates = subjects.duplicated(subset=['first_name', 'last_name', 'gender', 'age'], keep=False)
    print(duplicates)

    cleanDf = subjects.drop_duplicates(subset=['first_name', 'last_name', 'gender', 'age'])






# WRITTEN RESPONSE
# write your comments on the plot here