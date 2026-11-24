Q1 = df['duration'].quantile(0.25)
Q3 = df['duration'].quantile(0.75)

IQR = Q3 - Q1

low = Q1 - (1.5 * IQR)
high = Q3 + (1.5 * IQR)

target = df[(df['duration'] >= low) & (df['duration'] <= high)]['duration'].mean()

print(f'{target:.2f}')

# 결측치 처리 및 그룹별 집계

df['score'] = df['score'].fillna(df['score'].median())

group_mean = df.groupby('group')['score'].mean()    # groupby 사용시 그룹이 인덱스가 된다.
max_mean_group = group_mean.idxmax()    # id가 나오는거 아닌가?

max_score_std = df[df['group'] == max_mean_group]['score'].std()

print(f'{max_score_std:.2f}')

df = df.sort_values('sales', ascending=False)

N = int(len(df) * 0.2)

df = df.sort_values(
    by=['sales', 'profit'],
    ascending=[False, False]
)

target = df.head(N)

print(f'{target['profit'].mean():.2f}')

# 한 그룹 기준으로 정렬할때는 by가 생략되는건가?
df = df.sort_values(by=['age', 'salary'], ascending=[True, False])
# python에서 sort(reverse=True)는 내림차순을 의미한다. 여기서는 반대인가?
N = int(len(df) * 0.3)

target = df.head(N)

print(f'{target['salary'].mean():.2f}')

# 작업형 2유형, 머신러닝 데이터 전처리

medi = X_train.median(numeric_only=True)

X_train = X_train.fillna(medi)
X_test = X_test.fillna(medi)

X_train = pd.get_dummies(X_train)
X_test = pd.get_dummies(X_test)

X_test = X_test.reindex(
    columns=X_train.columns, fill_value=0
)   # columns 복수형 맞나? / 복수형 맞다.

# 학습용, 예측용 데이터 프레임이 이미 주어저 있는데 분할하라고? 

X_train, X_val, y_train, y_val = train_test_split(
    X_train, y_train, test_size=0.2, random_state=42, stratify=y_train
)

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score, f1_score

model = RandomForestClassifier(n_estimators=100, random_state=42)

model.fit(X_train, y_train)

val_pred = model.predict(X_val)

proba = model.predict_proba(X_test)[:, 1]

accuracy = accuracy_score(y_val, val_pred)
F1 = f1_score(y_val, val_pred)
ROC_AUC = roc_auc_score(y_val, proba)    # 세 함수 모두 pred 값을 사용하는게 맞나?
# 아니다. 록 엌은 proba 써야한다. 다른거는 predict가 맞고.

print(accuracy, F1, ROC_AUC)

pred = pd.DataFrame({"pred":proba})

pred.to_csv("result.csv", index=False)

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, root_mean_squared_error, r2_score

model = RandomForestRegressor(n_estimators=100, random_state=42)

model.fit(X_train, y_train)

val_pred = model.predict(X_val)

MAE = mean_absolute_error(y_val, val_pred)
MSE = mean_squared_error(y_val, val_pred)
RMSE = root_mean_squared_error(y_val, val_pred)
R2 = r2_score(y_val, val_pred)  # 얘네는 다 pred로 구하는 함수들 맞지?

test_pred = model.predict(X_test)

price = pd.DataFrame({"price":test_pred})

price.to_csv("result.csv", index=False)

# 작업형 3유형
from scipy.stats import ttest_ind

# 귀무가설(H0): 두 집단의 평균 성적은 같다
# 대립가설(H1): 두 집단의 평균 성적은 다르다
# 두 집단의 평균 성적이 다른지 확인하기 위해 독립 검정 ttest_ind를 사용했다. 맞았다!

stat, p = ttest_ind(A, B, equal_var=False)  # 등분산이 아님

# 양측 검정이 뭔데?
"""
양측 검정: tow-sided / 두 집단의 평균이 다른지만 측정
우측 검정: greater / A의 평균이 B보다 큰가?
좌측 검정: less / A의 평균이 B보다 작은가?
alternative='two-sided'
"""

print(f'{stat:.4f} {p:.4f}')

print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

from scipy.stats import ttest_rel

# 귀무가설(H0): 교육 전, 후 성적은 같다
# 대립가설(H1): 교육 전, 후 성적은 다르다.

stat, p = ttest_rel(after, before, alternative='greater')

print(f'{stat:.4f} {p:.4f}')

print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

from scipy.stats import ttest_1samp

stat, p = ttest_1samp(weight, popmean=500, alternative='less')  # 1samp ttest에서도 alternative를 사용하나?
# 사용할 수 있다. 작으면 작다 해라
# 귀무가설(H0): 제품의 무게는 평균 500g이다
# 대립가설(H1): 제품의 평균 무게는 500g보다 작다

print(f'{stat:.4f} {p:.4f}')

print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

from scipy.stats import f_oneway

# 귀무가설(H0): 세 그룹의 평균은 같다
# 대립가설(H1): 세 그룹의 평균은 같지 않다.

stat, p = f_oneway(A, B, C, equal_var=True) # equal_var = Ture면 생략해도 동일하게 작동하나?
# ANOVA는 보통 등분산인가? / 그렇다. equal_var의 기본값은 True, 등분산이다.

print(f'{stat:.4f} {p:.4f}')

print('귀무가설 기각' if p < 0.05 else '귀무가설 기각 실패')

from scipy.stats import chi2_contingency

# 귀무가설(H0): 고객 성별과 상품 구매 여부는 독립적이다
# 대립가설(H1): 고객 성별과 상품 구매 여부에는 상관관계가 존재한다

table = pd.crosstab(df['gender'], df['purchase'])   # 크로스탭, 행 나열

stat, p, dof, expected = chi2_contingency(table)

print(f'{stat:.4f} {p:.4f} {int(dof)}')

print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

import pandas as pd
from scipy.stats import chisquare

# 귀무가설: 주사위의 각 눈이 나올 확률은 모두 1/6이다.
# 대립가설: 적어도 하나의 눈이 나올 확률이 1/6과 다르다.

stat, p = chisquare(observed, expected)

print(f'{stat:.4f} {p:.4f}')

print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 선형 상관관계 분석: pearsonr

import pandas as pd
from scipy.stats import pearsonr

stat, p = pearsonr(housr, score)

# 귀무가설: 공부 시간과 시험 성적 사이에는 선형 상관관계가 없다
# 대립가설: 있다

print(f'{stat:.4f} {p:.4f}')

print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 상관계수의 부호는 어느 방향으로 상관관계가 있는지 나타낸다. 비례, 반비례 / + , -

import pandas as pd
from scipy.stats import chi2_contingency

table = pd.crosstab(df['age_group'], df['membership'])  # 판다스 메서드구나! 테이블 만드는 크로스탭은

stat, p, dof, expected = chi2_contingency(table)

print(f'{stat:.4f} {p:.4f}')
print(dof, expected)
print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 귀무가설: 연령대와 멤버십 가입은 독립적이다
# 대립가설: 아니, 연관성이 있다.

import pandas as pd
from scipy.stats import chisquare

# 귀무가설: 각 상품은 기업이 주장하는 구매 비율대로 판매된다
# 대립가설: 아니다. 하나라도 다르다.
# chisquare()에는 비율이 아니라 빈도(개수)를 던져야 한다.
expected = [sum(observed) * r for r in ratio]
stat, p = chisquare(observed, expected)
# chisquare의 기대빈도가 stat인가?
print(f'{stat:.4f} {p:.4f}')
print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

from scipy.stats import chisquare

expected = [sum(observed) * r for r in ratio]

stat, p = chisquare(observed, expected)

print(expected)
print(f'{stat:.4f} {p:.4f}')
print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 귀무가설: 표본 데이터는 정규분포가 아닌 모집단에서 추출되었다
# 대립가설: 표본 데이터는 정규분포인 모집단에서 추출되었다.

from scipy.stats import shapiro

# 귀무가설: 표본 데이터는 정규분포를 따르는 모집단에서 추출되었다
# 대립가설: 표본 데이터는 정규분포를 따르지 않는 모집단에서 추출되었다.

stat, p = shapiro(data)

print(f'{stat:.4f} {p:.4f}')
print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 그렇습니다. 대립가설이 참이라고 하면 정규분포를 따르지 않는 데이터가 나올 확률이 극히 작습니다.

# 정규성 검정 실전 변형 재시험

# 귀무가설: 데이터는 정규분포를 따르는 데이터에서 추출되었다.
# 대립가설: 데이터는 정규분포가 아닌 데이터에서 추출되었다

from scipy.stats import shapiro

target = df[df['group'] == 'A']['score']
stat, p = shapiro(target)

print(f'{stat:.4f} {p:.4f}')
print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 귀무가설을 기각하고 대립가설을 채택합니다.

from scipy.stats import shapiro

A_stat, A_p = shapiro(A)
B_stat, B_p = shapiro(B)

print(A_p, B_p)

# 정규분포라고 확정할 수 없습니다. 정규분포라고 확정할 수 있는 근거가 부족합니다.

from scipy.stats import ttest_ind

stat, p = ttest_ind(A, B, equal_var=False, alternative='greater')
# ttest_ind에는 반드시!!!!!!!! equal_var=False이 필요하다.

# 귀무가설: A공정의 평균 무게는 B 공정보다 작거나 같다
# 대립가설: A공정의 평균 무게는 B 공정보다 크다

print(f'{stat:.4f} {p:.4f}')
print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 독립표본 t검정 최종 재시험

from scipy.stats import ttest_ind

# 귀무가설: A회사의 평균 배송 시간은 B 회사보다 크거나 같다
# 대립가설: A회사의 평균 배송 시간은 B 회사보다 짧다

stat, p = ttest_ind(A, B, equal_var=False, alternative='less')

print(f'{stat:.4f} {p:.4f}')
print("귀무가설 기각" if p < 0.05 else "귀무가설 기각 실패")

# 그럴 수 없습니다. 짧지 않다고 확정할 수 있는 근거는 없습니다,

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from sklearn.ensemble import RandomForestClassifier

X_train, X_val, y_train, y_val = train_test_split(
    X_train, y_train, test_size=0.2, random_state=42, stratify=y_train
)

model = RandomForestClassifier(n_estimators=100, random_state=42)

model.fit(X_train, y_train)

val_pred = model.predict(X_val)
val_proba = model.predict_proba(X_val)[:, 1]

accuracy = accuracy_score(y_val, val_pred)
precision = precision_score(y_val, val_pred)
recall = recall_score(y_val, val_pred)
F1 = f1_score(y_val, val_pred)
ROC = roc_auc_score(y_val, val_proba)

print(accuracy, precision, recall, F1, ROC)

test_pred = model.predict_proba(X_test)[:, 1]   # 분류 문제니까 proba가 옳은 선택이지?

pred = pd.DataFrame({"pred":test_pred})

pred.to_csv("result.csv", index=False)

# 회귀 모델 전처리 조합 재시험

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, root_mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor

X_train, X_val, y_train, y_val = train_test_split(
    X_train, y_train, test_size=0.2, random_state=42
)

medi = X_train.median(numeric_only=True)
X_train = X_train.fillna(medi)
X_val = X_val.fillna(medi)
X_test = X_test.fillna(medi)

X_val = pd.get_dummies(X_val)
X_test = pd.get_dummies(X_test)

X_val = X_val.reindex(
    columns=X_train.columns, fill_value=0
)
X_test = X_test.reindex(
    columns=X_train.columns, fill_value=0
)

model = RandomForestRegressor(n_estimators=100, random_state=42)

model.fit(X_train, y_train)

val_pred = model.predict(X_val)

MAE = mean_absolute_error(y_val, val_pred)
MSE = mean_squared_error(y_val, val_pred)
RMSE = root_mean_squared_error(y_val, val_pred)
R2 = r2_score(y_val, val_pred)

test_pred = model.predict(X_test)

price = pd.DataFrame({"price":test_pred})
price.to_csv("result.csv", index=False)

# 데이터 전처리 최종 백지 재시험
import pandas as pd
from sklearn.model_selection import train_test_split

X_train, X_val, y_train, y_val = train_test_split(
    X_train, y_train, test_size=0.2, random_state=42
)

medi = X_train.median(numeric_only=True)

X_train = X_train.fillna(medi)
X_val = X_val.fillna(medi)
X_test = X_test.fillna(medi)

X_train = pd.get_dummies(X_train)
X_val = pd.get_dummies(X_val)
X_test = pd.get_dummies(X_test)

X_val = X_val.reindex(columns=X_train.columns, fill_value=0)
X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

print(X_train.shape, X_val.shape, X_test.shape)

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = RandomForestClassifier(X_train, y_train)

proba = model.predict_proba(X_val)[:, 1]

ROC = roc_auc_score(y_val, proba)
print(ROC)

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(X_train, y_train)

pred = model.predict(X_val)

RMSE = mean_squared_error(y_val, pred) ** 0.5

print(RMSE)