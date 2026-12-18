(select 'Fall' as season , 
p.category as category ,
sum(s.quantity) as total_quantity, 
sum(s.price*s.quantity) as total_revenue 
from sales s inner join products p on 
s.product_id = p.product_id where 
month(s.sale_date) in (9,10,11) 
group by p.category order by total_quantity desc ,
total_revenue desc limit 1)
union all
(select 'Spring' as season , 
p.category as category ,
sum(s.quantity) as total_quantity, 
sum(s.price*s.quantity) as total_revenue 
from sales s inner join products p on 
s.product_id = p.product_id where 
month(s.sale_date) in (3,4,5) 
group by p.category order by total_quantity desc ,
total_revenue desc limit 1) 
union all
(select 'Summer' as season , 
p.category as category ,
sum(s.quantity) as total_quantity, 
sum(s.price*s.quantity) as total_revenue 
from sales s inner join products p on 
s.product_id = p.product_id where 
month(s.sale_date) in (6,7,8) 
group by p.category order by total_quantity desc ,
total_revenue desc limit 1)
union all
(select 'Winter' as season , 
p.category as category ,
sum(s.quantity) as total_quantity, 
sum(s.price*s.quantity) as total_revenue 
from sales s inner join products p on 
s.product_id = p.product_id where 
month(s.sale_date) in (1,2,12) 
group by p.category order by total_quantity desc ,
total_revenue desc limit 1);