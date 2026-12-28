-- Fails if the same station appears twice in a snapshot
select station_id, snapshot_at
from {{ ref('stg_bikepoint') }}
group by station_id, snapshot_at
having count(*) > 1
