from pathlib import Path
import numpy as np
import pandas as pd

def generate(n=10000):
    rng=np.random.default_rng(42)
    catalog={'Electronics':[('Headphones',1800),('Keyboard',1200),('Monitor',12500)],'Home':[('Lamp',900),('Chair',3500),('Cookware',2200)],'Fashion':[('Shirt',850),('Shoes',2400),('Jacket',3200)],'Grocery':[('Tea',250),('Rice',650),('Snacks',120)]}
    rows=[]
    for i in range(n):
        cat=str(rng.choice(list(catalog))); product,price=catalog[cat][rng.integers(3)]
        rows.append((f'O{i+1:05}',f'C{rng.integers(1,2201):04}',pd.Timestamp('2024-01-01')+pd.Timedelta(days=int(rng.integers(731))),str(rng.choice(['North','South','East','West','Central'])),cat,product,int(rng.integers(1,6)),price,round(price*rng.uniform(.48,.78),2),float(rng.choice([0,.05,.1,.15,.25]))))
    return pd.DataFrame(rows,columns=['order_id','customer_id','date','region','category','product','quantity','unit_price','unit_cost','discount'])
if __name__=='__main__':
    path=Path(__file__).parent/'data'/'sales.csv'; path.parent.mkdir(exist_ok=True); generate().to_csv(path,index=False); print(path)
