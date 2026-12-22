# python libraries--1 pandas 2. numpy 3.matplotlib 
# sales data analysis
import pandas as pd

data=pd.read_csv('sales_dataset_100_rows.csv')

# checking the dataset
# print(data)

# csv file to DataFrame
df=pd.DataFrame(data)
# print (type(df))

# sales=df['salesAmount'].to_numpy()
# quantity=df['quantity'].to_numpy()


# print ("Total sales:",np.sum(sales))
 
total_quantity=data.groupby("category")["sales_Amount"].sum()
# print (total_quantity)

total_quantity=df.total_quantity.sort_values(ascending=False)
print (total_quantity)
total_quantity.plot(kind='bar',
                    colour='green')
# plt.title("category-wise sales")
# plt.xlable("category")
# plt.show

product_quantity=df.groupby('product')["Quantity"].sum()

product_quantity= product_quantity.sort_values