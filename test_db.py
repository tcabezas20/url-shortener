from database import engine

try:
    conn = engine.connect()
    print("✅ Conectado a AWS RDS correctamente")
    conn.close()
except Exception as e:
    print("❌ Error:", e)