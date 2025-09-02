import pandas as pd


def transform_data(cd):
    # split name into two new columns
    cd_split = cd["name"].str.split(" ",expand=True)
    cd['first_name'] = cd_split[0].str.strip() # Strip any extra spaces
    cd['last_name'] = cd_split[1].str.strip().fillna('') # Handle cases with only a first name and strip
    # drop the original 'name' column
    cd = cd.drop(columns=["name"])
    return cd

def transaction_data(td):
    #changing the column names 
    td=td.rename(columns={'transaction_id': 'order_id', 'transaction_date': 'order_date'})
    return td