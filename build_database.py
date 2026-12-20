import sqlite3
from pathlib import Path
from analytics import load_data
if __name__=='__main__':
    path=Path(__file__).parent/'data'/'retail.db'
    with sqlite3.connect(path) as conn: load_data().to_sql('sales',conn,if_exists='replace',index=False)
    print(path)
