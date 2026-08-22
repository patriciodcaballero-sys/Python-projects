import pandas as pd,matplotlib.pyplot as plt, numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import openpyxl

df=pd.read_excel('C:/Users/patri/OneDrive/Documentos/Facu/Segundo semestre/Periodo 3/Random things/A00843576_Evidence2_Project.xlsx')
df.head()
descrip_stats = df.describe()
print(descrip_stats)#Max budget
# Maximum budget
max_budget = df.loc[df['Budget'].idxmax()]
print("The maximum budget along the semester was:"+str(max_budget))


# Minimum budget
min_budget = df.loc[df['Budget'].idxmin()]
print("The minimum budget along the semester was:"+str(min_budget))

 #Type of activity
activity_expenses = df.groupby('Type')['Budget'].sum()

most_money = activity_expenses.idxmax()
least_money = activity_expenses.idxmin()

print("Activity where you spent the most money:", most_money)
print("Activity where you spent the least money:", least_money) #Days recorded
days_recorded = df['Date (dd/mm/yy)'].nunique()

print("Number of days recorded:", days_recorded) #Total expenses
total_expenses = df['Cost'].sum()

print("Total expenses this semester:", total_expenses) #Total savings 
total_savings=df['Budget'].sum()-total_expenses
print("The total saving during this semester:", total_savings) 
# How long in days do i need to buy me a self-gift
   #Total days recorded
days_recorded = df['Date (dd/mm/yy)'].nunique()

    # Average daily savings
average_daily_savings = total_savings / days_recorded

print("Average daily savings:", average_daily_savings)

    # Price of the watch
watch_price = 2148000

    # Days needed to save
days_needed = watch_price / average_daily_savings
years_needed = days_needed / 365

print("Days needed to buy the watch:", round(days_needed))
print("Years needed to buy the watch:", round(years_needed, 2))

df = df.iloc[:,3:9] 
df.info()
df.isnull().sum()
df = df.dropna()
df.isnull().values.any()
df.columns
x = df[['Budget', 'Time invested', 'Type', 'Moment', 'No. of people']].values # independent variables
y = df['Cost'].values # dependent variable
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=0)
y_test
model_regression = LinearRegression()
model_regression.fit(x_train, y_train) 


# machine learning based on our data
x_labels = ['Budget', 'Time invested', 'Type', 'Moment', 'No. of people']

c_label = ['Coefficients']
coeff_df = pd.DataFrame(model_regression.coef_, x_labels, c_label)

#print(coeff_df)
y_pred = model_regression.predict(x_test) # makes the prediction with the generated model
residuals = pd.DataFrame({'Real': y_test, 'Prediction': y_pred, 'Residual': y_test - y_pred})

residuals = residuals.sample(n = 30)

residuals = residuals.sort_values(by='Real')

#print("The residual values are:\n" +str(residuals))
print("The value of r square is: "+str(r2_score(y_test, y_pred))) 



# Plotting the residuals
plt.scatter(np.arange(len(residuals)), residuals['Real'], label="Real")
plt.scatter(np.arange(len(residuals)), residuals['Prediction'], label="Prediction")
plt.title("Cost Comparison: Real and Prediction")
plt.xlabel("Cost observations")
plt.ylabel("Costs")
plt.legend(loc='upper left')
plt.show() 