import pandas as pd
from datetime import datetime


def preprocess_data(df):

    # Change Dt_Customer to proper datetime datatype
    df['Dt_Customer'] = pd.to_datetime(
        df['Dt_Customer'],
        dayfirst=True
    )

    # Fill missing values in Income with median
    df['Income'] = df['Income'].fillna(
        df['Income'].median()
    )

    # Remove Income outliers using IQR method
    Q1 = df['Income'].quantile(0.25)
    Q3 = df['Income'].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    df = df[
        (df['Income'] >= lower_bound) &
        (df['Income'] <= upper_bound)
    ]

    # Drop unnecessary columns
    df.drop('ID', axis=1, inplace=True)

    # Remove constant columns
    df.drop(
        ['Z_CostContact', 'Z_Revenue'],
        axis=1,
        inplace=True
    )

    # Create Age
    df['Age'] = 2014 - df['Year_Birth']

    # Create total children
    df['Children'] = (
        df['Kidhome'] +
        df['Teenhome']
    )

    # Create total spending
    df['total_spending'] = (
        df['MntWines'] +
        df['MntFruits'] +
        df['MntMeatProducts'] +
        df['MntFishProducts'] +
        df['MntSweetProducts'] +
        df['MntGoldProds']
    )

    # Create total purchases
    df['Total_purchases'] = (
        df['NumWebPurchases'] +
        df['NumCatalogPurchases'] +
        df['NumStorePurchases']
    )

    # Create total campaign acceptance
    df['Accepted_Campaigns'] = (
        df['AcceptedCmp1'] +
        df['AcceptedCmp2'] +
        df['AcceptedCmp3'] +
        df['AcceptedCmp4'] +
        df['AcceptedCmp5']
    )

    return df