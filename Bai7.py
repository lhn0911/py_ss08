import pandas as pd
import numpy as np

data = {
    'name': ['An', 'Bình', 'Châu', 'Dũng'],
    'age': [20, np.nan, 22, 21],
    'score': [8.5, np.nan, 7.0, 9.0],
    'city': ['Hà Nội', 'HCM', np.nan, 'Hà Nội']
}

df = pd.DataFrame(data)
print("=== DỮ LIỆU GỐC ===")
print(df)
print("\nDữ liệu thiếu:")
print(df.isnull().sum())

df['age'] = df['age'].fillna(df['age'].mean())
df['score'] = df['score'].fillna(df['score'].median())
df['city'] = df['city'].fillna(df['city'].mode()[0])

df['score_category'] = df['score'].apply(
    lambda x: 'Xuất sắc' if x >= 9 else 'Giỏi' if x >= 8 else 'Khá' if x >= 7 else 'Trung bình')
df['is_hanoi'] = (df['city'] == 'Hà Nội').astype(int)

df['city'] = df['city'].astype('category')
df['score_category'] = df['score_category'].astype('category')

df['age_scaled'] = (df['age'] - df['age'].mean()) / df['age'].std()
df['score_scaled'] = (df['score'] - df['score'].mean()) / df['score'].std()

print("\n=== KẾT QUẢ CUỐI ===")
print(df)
df.to_csv('cleaned_data.csv', index=False, encoding='utf-8')
