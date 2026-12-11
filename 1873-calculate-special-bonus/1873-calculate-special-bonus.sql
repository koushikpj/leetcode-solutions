select employee_id , ifnull(case when employee_id%2!=0 and name not like 'M%' then salary else null end,0) as bonus from Employees
order by employee_id asc;