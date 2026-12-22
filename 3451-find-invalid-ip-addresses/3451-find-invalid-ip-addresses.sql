select ip,count(ip) as invalid_count from logs where is_ipv4(ip) = 0 
or ip regexp '(^|\\.)0[0-9]+' group by ip order by invalid_count desc,
ip desc;
