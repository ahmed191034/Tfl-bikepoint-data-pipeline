select *
from {{ ref('stg_bikepoint') }}
where bikes < 0 or empty_docks < 0 or docks < 0
