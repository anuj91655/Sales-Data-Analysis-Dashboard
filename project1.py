import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("supermarket_sales -.csv")

df["Date"]=pd.to_datetime(df["Date"])


df['Month'] = df['Date'].dt.to_period('M')
Monthly_revenue=df.groupby('Month')['Total'].sum()

plt.figure(figsize=(8,5))
Monthly_revenue.plot(kind="line",marker="o",color="red")

plt.title("Monthly revenue trades")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid("true")
plt.show()

Product_sell=df.groupby('Product line')['Total'].sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))
Product_sell.plot(kind='bar',color='black')

plt.title("Best-selling products")
plt.xlabel("Product line")
plt.ylabel('Total revenue')
plt.xticks(rotation=45)
plt.show()


City_sales=df.groupby('City')['Total'].sum().sort_values(ascending=False)

plt.figure(figsize=(10,6))
City_sales.plot(kind='bar',color='blue')
plt.title('Most profitable regions')
plt.xlabel('City')
plt.ylabel('Total revenue')
plt.show()

Customer_spent=df.groupby('Customer type')['Total'].mean()

plt.figure(figsize=(6,5))
Customer_spent.plot(kind='bar',color='orange')
plt.title('Average spend by customer type')
plt.xlabel('Customer type')
plt.ylabel('Average spend')
plt.show()


Payment_dist = df['Payment'].value_counts()

plt.figure(figsize=(6,6))
Payment_dist.plot(kind="pie",autopct='%1.1f%%',startangle=90,color=['bule','green','pink'])
plt.title('Payment method distribution')
plt.ylabel("")
plt.show()
