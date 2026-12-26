select s1.student_id,s1.subject,s1.score as first_score,s2.score as latest_score
from Scores s1 inner join Scores s2 on s1.student_id = s2.student_id and
s1.subject = s2.subject and s1.exam_date = (select min(c1.exam_date) from Scores c1
where c1.student_id = s1.student_id and c1.subject = s1.subject)
and s2.exam_date = (select max(c1.exam_date) from Scores c1 where
c1.student_id = s1.student_id and c1.subject = s1.subject) and s1.score<s2.score 
order by student_id asc,subject asc;