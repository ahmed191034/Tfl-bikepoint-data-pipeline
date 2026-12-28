-- Clean names and types, and flag the two states that matter to riders
select
    station_id,
    station_name,
    lat,
    lon,
    ingested_at              as snapshot_at,
    cast(ingested_at as date) as snapshot_date,
    cast(nb_bikes as integer)          as bikes,
    cast(nb_docks as integer)          as docks,
    cast(nb_empty_docks as integer)    as empty_docks,
    cast(nb_standard_bikes as integer) as standard_bikes,
    cast(nb_ebikes as integer)         as ebikes,
    nb_bikes = 0       as is_empty,
    nb_empty_docks = 0 as is_full
from {{ source('raw', 'bikepoint_history') }}
