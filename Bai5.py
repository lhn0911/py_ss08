import pandas as pd

students_data = """id,name
1,An
2,Binh
3,Chau"""

with open('students.csv', 'w', encoding='utf-8') as f:
    f.write(students_data)

scores_data = """id,score
1,8
2,9
3,7
1,9
2,8
3,6
1,7
2,10
3,8"""

with open('scores.csv', 'w', encoding='utf-8') as f:
    f.write(scores_data)

students_df = pd.read_csv('students.csv')
scores_df = pd.read_csv('scores.csv')

print(students_df)
print(scores_df)

merged_df = pd.merge(students_df, scores_df, on='id')
print(merged_df)

result_df = merged_df.groupby(['id', 'name']).agg(
    score_min=('score', 'min'),
    score_max=('score', 'max'),
    score_mean=('score', 'mean')
).reset_index()

print(result_df)

result_df.to_csv('report.csv', index=False, float_format='%.1f')


report_check = pd.read_csv('report.csv')
print(report_check)
