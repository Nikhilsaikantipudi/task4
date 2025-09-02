
from load import extract_from_sql,connect_to_ssmss,insert_data

from transform import transform_data,transaction_data
import pandas as pd


customers_df=pd.read_csv(r"D:\DOWNLOADS\TEST 2\TEST\us_customer_data 3.csv")
transaction_df=pd.read_csv(r"D:\DOWNLOADS\TEST 2\TEST\transaction_data 2.csv")

transformed_cd=transform_data(customers_df)

transformed_td=transaction_data(transaction_df)

cd=insert_data(transformed_cd,"customers")
print(cd)

td=insert_data(transformed_td,"transaction")
print(td)
# main.py

def main():
    # Step 1: connect
    engine = connect_to_ssmss()

    # Step 2: extract customers
    customers_df = extract_from_sql(engine, "SELECT * FROM customers")
    print("✅ Customers data:")
    print(customers_df)


    # Step 3: extract orders
    transaction_df = extract_from_sql(engine, "SELECT * FROM [dbo].[transaction]")
    print("✅ transaction data:")
    print(transaction_df)
    
    #step 4:# Merge in pandas
    unified_customer_view = pd.merge(customers_df, transaction_df,
        on="customer_id",
        how="inner"  ) # or "left" to keep all customers
    

    print("✅ Unified Customer View")
    print(unified_customer_view.head())
    
if __name__ == "__main__":
    main()
