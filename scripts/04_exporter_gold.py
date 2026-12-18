"""Exporte la table Gold en CSV pour Power BI."""
import duckdb
con = duckdb.connect("data/entrepot.duckdb")
con.execute("COPY gold_ventes TO 'data/gold_ventes.csv' (HEADER, DELIMITER ',')")
n = con.execute("SELECT COUNT(*) FROM gold_ventes").fetchone()[0]
print(f"data/gold_ventes.csv exporté ({n} lignes) -> à ouvrir dans Power BI")
