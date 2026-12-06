-- Write your query below
select u.name,(case when sum(t.distance)>0 then sum(t.distance) else 0 end)as travelled_distance from users as u left join rides as t on u.id=t.user_id
group by u.id
order by travelled_distance desc,name