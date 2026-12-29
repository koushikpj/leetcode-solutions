select d1.driver_id,d1.driver_name,
round(avg(case when month(t1.trip_date) in (1,2,3,4,5,6) then (t1.distance_km/t1.fuel_consumed) end),2) as first_half_avg,
round(avg(case when month(t1.trip_date) in (7,8,9,10,11,12) then (t1.distance_km/t1.fuel_consumed) end),2) as second_half_avg ,
round((avg(case when month(t1.trip_date) in (7,8,9,10,11,12) then (t1.distance_km/t1.fuel_consumed) end)-avg(case when month(t1.trip_date) in (1,2,3,4,5,6) then (t1.distance_km/t1.fuel_consumed) end)),2) as efficiency_improvement
from drivers d1 inner join trips t1 on 
d1.driver_id=t1.driver_id group by d1.driver_id,d1.driver_name having second_half_avg>first_half_avg order by efficiency_improvement desc,driver_name asc;