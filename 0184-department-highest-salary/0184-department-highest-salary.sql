select d.name as Department , kpj.ename as Employee , kpj.esalary as Salary from 
(select e1.id as eid, e1.name as ename , e1.salary as esalary , e1.departmentId 
as edep from employee e1 inner join 
( select departmentId , max(salary) as salary from Employee group by departmentId) t 
on e1.salary = t.salary and e1.departmentId = t.departmentId ) kpj inner join 
Department d on kpj.edep = d.id;
