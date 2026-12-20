import streamlit as st
import plotly.express as px
from analytics import load_data, metrics, monthly, customers, sql_summary
st.set_page_config(page_title='Retail Intelligence',page_icon='📊',layout='wide')
st.title('Retail Sales & Customer Intelligence')
st.caption('2024–2025 • Synthetic retail transactions • Currency: INR')
@st.cache_data
def data(): return load_data()
df=data()
st.sidebar.header('Filters')
regions=st.sidebar.multiselect('Region',sorted(df.region.unique()),default=sorted(df.region.unique()))
categories=st.sidebar.multiselect('Category',sorted(df.category.unique()),default=sorted(df.category.unique()))
dates=st.sidebar.date_input('Order dates',(df.date.min().date(),df.date.max().date()),min_value=df.date.min().date(),max_value=df.date.max().date())
if len(dates)!=2: st.info('Select both start and end dates.'); st.stop()
f=df[df.region.isin(regions)&df.category.isin(categories)&df.date.dt.date.between(*dates)]
if f.empty: st.warning('No transactions match these filters.'); st.stop()
m=metrics(f)
for col,(label,value) in zip(st.columns(6), [('Revenue',f'₹{m["revenue"]:,.0f}'),('Profit',f'₹{m["profit"]:,.0f}'),('Orders',f'{m["orders"]:,}'),('Customers',f'{m["customers"]:,}'),('Margin',f'{m["margin"]:.1f}%'),('Avg order',f'₹{m["aov"]:,.0f}')]): col.metric(label,value)
a,b,c=st.tabs(['Sales overview','Customers & products','SQL & data'])
with a:
    st.plotly_chart(px.line(monthly(f),x='month',y=['revenue','profit'],markers=True,title='Monthly financial performance'),use_container_width=True)
    l,r=st.columns(2)
    l.plotly_chart(px.bar(sql_summary(f),x='region',y='revenue',title='Regional revenue'),use_container_width=True)
    r.plotly_chart(px.pie(f.groupby('category',as_index=False).revenue.sum(),names='category',values='revenue',title='Category revenue share'),use_container_width=True)
with b:
    cust=customers(f); seg=cust.groupby('segment',as_index=False).agg(customers=('customer_id','count'),revenue=('revenue','sum'))
    st.plotly_chart(px.bar(seg,x='segment',y='customers',title='Customer segments (within selected period)'),use_container_width=True)
    p=f.groupby('product',as_index=False)[['revenue','profit']].sum().sort_values('revenue',ascending=False)
    st.plotly_chart(px.bar(p,x='product',y=['revenue','profit'],barmode='group',title='Product performance'),use_container_width=True)
    st.dataframe(cust.sort_values('revenue',ascending=False),use_container_width=True)
with c:
    st.subheader('Regional performance calculated with SQLite')
    st.dataframe(sql_summary(f),use_container_width=True)
    st.dataframe(f,use_container_width=True)
    st.download_button('Download filtered CSV',f.to_csv(index=False),'filtered_sales.csv','text/csv')
