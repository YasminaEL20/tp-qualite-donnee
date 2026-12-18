-- Table finale (Gold) prête pour le reporting
select
    id_vente,
    client_id,
    produit,
    ville,
    quantite,
    prix_unitaire,
    round(quantite * prix_unitaire, 2) as montant_total,
    date_vente
from {{ ref('stg_ventes') }}
