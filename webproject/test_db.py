import pyodbc

try:
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"  # or 'localhost' for default
        "DATABASE=YourDatabaseName;"
        "Trusted_Connection=yes;"
    )
    print("✅ Connected successfully!")
except Exception as e:
    print("❌ Connection failed:", e)
