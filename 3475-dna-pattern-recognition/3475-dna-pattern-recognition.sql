select sample_id , dna_sequence , species ,
ifnull(case when dna_sequence like 'ATG%' then 1 else null end ,0) as has_start, 
ifnull(case when dna_sequence like '%TAA' or  
dna_sequence like '%TAG' or dna_sequence like '%TGA' then 1 else null end ,0) as has_stop, 
ifnull(case when dna_sequence like '%ATAT%' then 1 else null end,0) as has_atat,
ifnull(case when dna_sequence like '%GGG%' then 1 else null end ,0) as has_ggg  from Samples  group by sample_id order by sample_id asc ;

