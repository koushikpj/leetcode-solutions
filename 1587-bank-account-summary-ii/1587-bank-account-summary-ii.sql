select u1.name , sum(t1.amount) as balance from Users u1 inner join 
Transactions t1 on u1.account = t1.account group by u1.account having 
balance>10000;