select s.product_id , p.product_name from Sales s inner join 
Product p on s.product_id = p.product_id 
group by s.product_id having max(sale_date) between 
'2019-01-01' and '2019-03-31' and min(sale_date) between 
'2019-01-01' and '2019-03-31';
