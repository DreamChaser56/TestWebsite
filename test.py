# requirements: azure-identity, pyodbc (or sqlalchemy on pyodbc)
import pyodbc
from azure.identity import DefaultAzureCredential

SQL_SERVER = "sqlsrv-webpool-priv.database.windows.net"  # same host name
SQL_DB = "appdb1"

cred = DefaultAzureCredential()
token = cred.get_token("https://database.windows.net/.default").token
token_bytes = bytes(token, "utf-8")

conn_str = (
    "Driver={ODBC Driver 18 for SQL Server};"
    f"Server={SQL_SERVER};Database={SQL_DB};"
    "Encrypt=yes;TrustServerCertificate=no;"
)
conn = pyodbc.connect(conn_str, attrs_before={1256: token_bytes})
cursor = conn.cursor()
cursor.execute("SELECT TOP 1 name FROM sys.objects")
print(cursor.fetchone())
conn
