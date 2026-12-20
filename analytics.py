import pandas as pd
import sqlite3
from pathlib import Path
DATA = Path(__file__).parent / 'data' / 'sales.csv'
def load_data(path=DATA):
    df = pd.read_csv(path, parse_dates=['date']).drop_duplicates('order_id')
    df = df.dropna(subset=['date','customer_id','region','category','product','quantity','unit_price','unit_cost','discount'])
    df = df[(df.quantity > 0) & (df.unit_price >= 0) & (df.unit_cost >= 0) & df.discount.between(0,1)] .copy()
    df['revenue'] = (df.quantity * df.unit_price * (1-df.discount)).round(2)
    df['profit'] = (df.revenue - df.quantity * df.unit_cost).round(2)
    return df

def metrics(df):
    revenue = df.revenue.sum(); profit = df.profit.sum(); orders = df.order_id.nunique()
    return dict(revenue=revenue, profit=profit, orders=orders, customers=df.customer_id.nunique(), margin=100*profit/revenue if revenue else 0, aov=revenue/orders if orders else 0)

def monthly(df):
    return df.assign(month=df.date.dt.to_period('M').astype(str)).groupby('month',as_index=False)[['revenue','profit']].sum()

def customers(df):
    c=df.groupby('customer_id',as_index=False).agg(orders=('order_id','nunique'),revenue=('revenue','sum'),last_purchase=('date','max'))
    c['segment']='One-time'; c.loc[c.orders.between(2,4),'segment']='Repeat'; c.loc[c.orders>=5,'segment']='Loyal'
    return c

def sql_summary(df):
    with sqlite3.connect(':memory:') as conn:
        df.to_sql('sales',conn,index=False)
        return pd.read_sql_query('SELECT region, ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit, COUNT(DISTINCT order_id) AS orders FROM sales GROUP BY region ORDER BY revenue DESC',conn)
