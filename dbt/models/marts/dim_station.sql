-- One row per station, using its most recent details
select station_id, station_name, lat, lon
from {{ ref('stg_bikepoint') }}
qualify row_number() over (partition by station_id order by snapshot_at desc) = 1
