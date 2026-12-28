-- One row per station per day
select
    station_id,
    snapshot_date,
    count(*)                                     as snapshots,
    avg(bikes)                                   as avg_bikes,
    avg(case when is_empty then 1.0 else 0 end)  as empty_rate,
    avg(case when is_full then 1.0 else 0 end)   as full_rate
from {{ ref('stg_bikepoint') }}
group by station_id, snapshot_date
