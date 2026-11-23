# 빅분기 D - 7
# 문제 1. 카이제곱 독립성 검정
# import pandas as pd
# from scipy.stats import chi2_contingency

# df = pd.DataFrame({
#     'gender': ['M'] * 20 + ['F'] * 20,
#     'purchase': [1] * 15 + [0] * 5
#               + [1] * 5 + [0] * 15
# })

# cross = pd.crosstab(df['gender'], df['purchase'])

# stat, p, dof, expected = chi2_contingency(cross)

# if p < 0.05:
#     print('귀무가설 기각')
# else:
#     print('귀무가설 기각 실패')


# from scipy.stats import chi2_contingency

# stat, p, dof, expected = chi2_contingency(cross)

# 작업형 3유형 - 대응표본 t검정

# import pandas as pd

# df = pd.DataFrame({
#     'before': [62, 71, 68, 75, 80, 64, 73, 69, 77, 66],
#     'after':  [70, 75, 74, 82, 85, 72, 79, 77, 81, 73]
# })

# from scipy.stats import ttest_rel

# stat, p = ttest_rel(
#     df['after'],
#     df['before']
#     alternative='greater'
# )

# if p < 0.05:
#     print('귀무가설 기각')
# else:
#     print('귀무가설 기각 실패')

# import pandas as pd

# df = pd.DataFrame({
#     'department': ['A'] * 8 + ['B'] * 8,
#     'score': [
#         72, 75, 78, 74, 77, 80, 76, 79,
#         81, 85, 83, 88, 80, 86, 84, 89
#     ]
# })

# from scipy.stats import ttest_isol

# a = df[df['department'] == 'A']['score']
# b = df[df['department'] == 'B']['score']

# stat, p = ttest_isol(a, b, equal_val=False)

# print(stat, p)

# if p < 0.05:
#     print('귀무가설 기각')
# else:
#     print('귀무가설 기각 실패')


# from scipy.stats import ttest_ind

# a = df[df['department'] == 'A']['score']
# b = df[df['department'] == 'B']['score']

# stat, p = ttest_ind(a, b, equal_var=False)

# print(stat, p)

# if p < 0.05:
#     print('귀무가설 기각')
# else:
#     print('귀무가설 기각 실패')


# import pandas as pd

# df = pd.DataFrame({
#     'program': ['A'] * 8 + ['B'] * 8 + ['C'] * 8,
#     'score': [
#         71, 75, 73, 78, 74, 76, 72, 77,
#         82, 85, 80, 87, 83, 86, 84, 88,
#         76, 79, 74, 81, 77, 80, 75, 78
#     ]
# })

# from scipy.stats import ANOVA

# A = df[df['program'] == 'A']['score']
# B = df[df['program'] == 'B']['score']
# C = df[df['program'] == 'C']['score']

# stat, p = ANOVA(A, B, C)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# from scipy.stats import f_oneway

# A = df[df['program'] == 'A']['score']
# B = df[df['program'] == 'B']['score']
# C = df[df['program'] == 'C']['score']

# stat, p = f_oneway(A, B, C)

# print(stat, p)
# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# 단일표본 t 검정
# import pandas as pd

# df = pd.DataFrame({
#     'weight': [
#         498, 502, 505, 497,
#         501, 503, 499, 506,
#         504, 500, 502, 508
#     ]
# })

# from scipy.stats import ttest_only

# target = df['weight']

# test, p = ttest_only(target)

# print(test, p)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# from scipy.stats import ttest_1samp

# target = df['weight']

# stat, p = ttest_1samp(target, popmean=500)

# import pandas as pd

# df = pd.DataFrame({
#     'study_hours': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
#     'score': [52, 55, 61, 59, 68, 72, 75, 79, 85, 88]
# })

# from scipy.stats import pyersonr

# stat, p = pyersonr(df['study_hours'], df['score'])

# print(stat, p)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

import numpy as np

observed = np.array([18, 31, 26, 25])
expected = np.array([25, 25, 25, 25])

# from scipy.stats import chi2_positive

# stat, p = chi2_positive(observed, expected)

# print(stat, p)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# from scipy.stats import chisquare

# stat, p = chisquare(observed, expected)

# print(stat, p)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# a = df[df['treatment'] == 'A']['score']
# b = df[df['treatment'] == 'B']['score']

# import pandas as pd
# from scipy.stats import ttest_rel

# stat, p = ttest_rel(a, b, equal_var=True)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# import pandas as pd
# from scipy.stats import chisquare

# stat, p = chisquare(df['life'], popmean=1000)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# import pandas as pd

# df = pd.DataFrame({
#     'before': [65, 70, 68, 75, 72, 80, 77, 69,
#                74, 71, 76, 73, 78, 67, 79],
#     'after':  [72, 74, 75, 79, 76, 85, 80, 74,
#                78, 75, 81, 77, 83, 72, 84]
# })

# from scipy.stats import ttest_rel

# stat, p = ttest_rel(df['after'], df['before'], relative='greater')

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# import pandas as pd

# df = pd.DataFrame({
#     'grade': ['VIP'] * 40 + ['Gold'] * 60
#              + ['Silver'] * 100,
#     'purchase': [1] * 32 + [0] * 8
#                 + [1] * 36 + [0] * 24
#                 + [1] * 40 + [0] * 60
# })

# from scipy.stats import f_oneshot

# A = df[df['grade'] == 'VIP']['purchase']
# B = df[df['grade'] == 'Gold']['purchase']
# C = df[df['grade'] == 'silver']['purchase']

# stat, p = f_oneshot(A, B, C)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# import pandas as pd

# df = pd.DataFrame({
#     'course': ['A'] * 6 + ['B'] * 6 + ['C'] * 6,
#     'score': [
#         71, 74, 73, 76, 72, 75,
#         82, 85, 83, 87, 84, 86,
#         77, 79, 78, 81, 76, 80
#     ]
# })

# from scipy.stats import f_oneway

# a = df[df['course'] == 'A']['score']
# b = df[df['course'] == 'B']['score']
# c = df[df['course'] == 'C']['score']

# stat, p = f_oneway(a, b, c)

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

# import pandas as pd

# df = pd.DataFrame({
#     'overtime': [5, 12, 8, 20, 15, 25,
#                  18, 10, 30, 22, 7, 28],
#     'stress': [32, 45, 38, 58, 49, 65,
#                55, 42, 75, 61, 35, 70]
# })

# from scipy.stats import pearsonr

# stat, p = pearsonr(df['overtime'], df['stree'])

# print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

import numpy as np

observed = np.array([35, 65, 55, 45])
expected = np.array([50, 50, 50, 50])

from scipy.stats import chisquare

stat, p = chisquare(observed, expected)

print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')