import pytest
from analytics import load_data, metrics, monthly, customers, sql_summary

def test_dataset():
    d=load_data(); assert len(d)==10000; assert d.order_id.is_unique; assert d.revenue.notna().all()
def test_calculations():
    d=load_data(); r=d.iloc[0]; assert r.revenue==pytest.approx(r.quantity*r.unit_price*(1-r.discount),abs=.01); assert r.profit==pytest.approx(r.revenue-r.quantity*r.unit_cost,abs=.01)
def test_reconciliation():
    d=load_data(); m=metrics(d); assert monthly(d).revenue.sum()==pytest.approx(m['revenue']); assert sql_summary(d).profit.sum()==pytest.approx(m['profit']); assert customers(d).orders.sum()==m['orders']
def test_empty():
    assert metrics(load_data().iloc[:0])['margin']==0
