select users.user_id as buyer_id, users.join_date , count(users.join_date) as orders_in_2019
from users inner join Orders on users.user_id = Orders.buyer_id and orders.order_date between '2019-01-01' and '2019-12-31' group by users.user_id , users.join_date
union
select users.user_id as buyer_id ,users.join_date , 0 as orders_in_2019
from users where user_id not in (
select users.user_id from users inner join Orders on users.user_id = Orders.buyer_id
and orders.order_date between '2019-01-01' and '2019-12-31') order by buyer_id;