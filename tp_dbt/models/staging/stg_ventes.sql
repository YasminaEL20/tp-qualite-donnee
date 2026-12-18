-- Nettoyage : lecture du CSV Bronze, typage, suppression des doublons
with source as (
    select * from read_csv_auto('data/ventes_bronze.csv')
),
dedoublonne as (
    select *, row_number() over (partition by id_vente order by date_vente) as rang
    from source
)
select
    cast(id_vente as integer)          as id_vente,
    trim(client_id)                    as client_id,
    trim(produit)                      as produit,
    trim(ville)                        as ville,
    cast(quantite as integer)          as quantite,
    cast(prix_unitaire as double)      as prix_unitaire,
    cast(date_vente as timestamp)      as date_vente
from dedoublonne
where rang = 1
