# 작업형 2유형 - 회귀
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error


train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

train = train.drop(columns=['id'])
test = test.drop(columns=['id'])

X = train.drop(columns=['sales'])
y = train['sales']

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, random_state=42
)

med = X_train.median(numeric_only=True)
X_train = X_train.fillna(med)
X_val = X_val.fillna(med)
test = test.fillna(med)

for df in (X_train, X_val, test):   # Missing이라는 문자열로 결측치를 채우는건가? 그런게 요구사항에 없었는데?
    df['region'] = df['region'].fillna('Missing')

X_train = pd.get_dummies(X_train)
X_val = pd.get_dummies(X_val)
test = pd.get_dummies(test)

# 회귀 문제는 열 일치 시킬 필요 없나? reindex로.
# 회귀 문제에서도 역시 필요하다.

X_val = X_val.reindex(
    columns=X_train.columns, fill_value=0
)
test = test.reindex(
    columns=X_train.columns, fill_value=0
)

model = RandomForestRegressor(n_estimators=100, random_state=42)

model.fit(X_train, y_train)

pred = model.predict(X_val)

MAE = mean_absolute_error(y_val, pred)

print(MAE)

# 테스트 데이터 예측? 이건 proba였나?
# 아니다. 그냥 pred를 집어넣는 거였나.
# 맞다. 하지만.. 검증 데이터가 아닌 test 데이터를 넣어야 한다.
test_pred = model.predict(test)

result = pd.DataFrame({"sales": test_pred})

result.to_csv("result.csv", index=False)    # pd가 빠져야 한다.

# 작업형 1유형 진단 테스트
idx = df.groupby('group')['sales'].idxmax()
target = df.loc[idx, 'age'] # 이렇게 loc 메서드를 사용할 수 있구나.

Q3 = df['score'].quantile(0.75)

target = df[df['score'] >= Q3]

target_mean = target['score'].mean()

print(f'{target_mean:.2f}')

# IQR 이상치 제거
Q1 = df['duration'].quantile(0.25)
Q3 = df['duration'].quantile(0.75)

IQR = Q3 - Q1

low = Q1 - 1.5 * IQR
hi = Q3 + 1.5 * IQR

target = df[(low <= df['duration']) & (df['duration'] <= hi)]['duration'].mean()

print(f'{target:.2f}')

