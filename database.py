import pandas as pd
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
# 1. MEMBUAT KONEKSI DATABASE
@st.cache_resource
def get_engine(database):
    config = st.secrets["mysql"]
    url = URL.create(
        drivername="mysql+mysqlconnector",
        username=config["user"],
        password=config["password"],
        host=config.get("host", "localhost"),
        port=int(config.get("port", 3306)),
        database=database)
    engine = create_engine(url, pool_pre_ping=True)
    return engine
# 2. MEMBACA QUERY SQL KE PANDAS DATAFRAME
@st.cache_data(ttl=600)
def read_query(database, query):
    with get_engine(database).connect() as conn:
        df = pd.read_sql_query(
            text(query),
            conn)
    return df
# 3. MENGUJI KONEKSI DATABASE
def test_connection(database):
    with get_engine(database).connect() as conn:
        result = conn.execute(
            text("SELECT 1"))
        return result.scalar() == 1