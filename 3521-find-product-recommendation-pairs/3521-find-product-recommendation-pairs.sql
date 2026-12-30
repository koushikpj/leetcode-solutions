select p1.product_id as product1_id,
p2.product_id as product2_id,
pi1.category as product1_category,
pi2.category as product2_category,
count(distinct p1.user_id) as customer_count
from ProductPurchases p1 inner join productpurchases p2 
on p1.user_id = p2.user_id and p1.product_id<p2.product_id 
inner join productInfo pi1 on p1.product_id = pi1.product_id 
inner join productInfo pi2 on p2.product_id = pi2.product_id
group by p1.product_id,p2.product_id having customer_count>=3
order by customer_count desc,product1_id asc,product2_id asc;
