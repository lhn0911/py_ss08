import pandas as pd

scores_series = pd.Series([7.5, 8.0, 6.5, 9.0, 8.5], name='score')
print(scores_series)
print()

data = {
    'name': ['An', 'Bình', 'Châu', 'Dũng', 'Hà'],
    'age': [20, 21, 22, 20, 23],
    'score': [7.5, 8.0, 6.5, 9.0, 8.5]
}

df = pd.DataFrame(data)
print("DataFrame:")
print(df)
print()

df.info()
print()

print(df.describe())
print()

high_scores = df.loc[df['score'] >= 8]
print(high_scores)
