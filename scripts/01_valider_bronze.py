"""Étape Great Expectations : validation des données entrantes (Bronze)."""
import sys
import pandas as pd
import great_expectations as gx

df = pd.read_csv("data/ventes_bronze.csv")

context = gx.get_context()
source = context.data_sources.add_pandas("bronze")
asset = source.add_dataframe_asset("ventes_bronze")
batch_def = asset.add_batch_definition_whole_dataframe("lot_complet")
batch = batch_def.get_batch(batch_parameters={"dataframe": df})

suite = context.suites.add(gx.ExpectationSuite(name="suite_bronze"))
suite.add_expectation(gx.expectations.ExpectTableRowCountToBeBetween(min_value=1))
suite.add_expectation(gx.expectations.ExpectColumnValuesToNotBeNull(column="id_vente"))
suite.add_expectation(gx.expectations.ExpectColumnValuesToBeUnique(column="id_vente"))
suite.add_expectation(gx.expectations.ExpectColumnValuesToNotBeNull(column="client_id"))
suite.add_expectation(gx.expectations.ExpectColumnValuesToBeBetween(column="quantite", min_value=1))
suite.add_expectation(gx.expectations.ExpectColumnValuesToBeBetween(column="prix_unitaire", min_value=0))
suite.add_expectation(gx.expectations.ExpectColumnValuesToBeInSet(
    column="ville", value_set=["Tetouan", "Tanger", "Rabat", "Casablanca", "Fes"]))

resultat = batch.validate(suite)

print("\n=== Great Expectations : validation des données Bronze ===")
for r in resultat.results:
    nom = r.expectation_config.type
    col = r.expectation_config.kwargs.get("column", "(table)")
    etat = "OK   " if r.success else "ECHEC"
    print(f"[{etat}] {nom} - {col}")

if not resultat.success:
    print("\n>>> Données Bronze REJETÉES : le pipeline s'arrête ici.")
    sys.exit(1)
print("\n>>> Données Bronze VALIDÉES : on passe à dbt.")
