select b1.book_id,b1.title,b1.author,b1.genre,
b1.publication_year,b1.total_copies as current_borrowers from library_books b1 
inner join borrowing_records b2 on b1.book_id = b2.book_id and 
b2.return_date is null group by b1.book_id having count(*) = b1.total_copies 
order by current_borrowers desc,title asc;