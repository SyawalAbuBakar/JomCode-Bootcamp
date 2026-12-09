-- Example 1 insert records
create schema if not exists lesson12;
create table if not exists lesson12.posts(
  id integer primary key,
  title text not null,
  views integer not null default 0
);
alter table lesson12.posts enable row level security;

insert into lesson12.posts(id, title, views)
values (1, 'Hello', 3), (2, 'Launch', 12), (3, 'Dinner', 11)
on conflict (id) do nothing;
select count(*) as post_count from lesson12.posts;

-- Example 2: Select and filter
select id, title
from lesson12.posts
where views >= 10
order by id;

-- Example 3: Update a record
update lesson12.posts
set title = 'Launch Day'
where id = 2;
select title from lesson12.posts where id = 2;

-- Example 4: Delete and inspect
delete from lesson12.posts where id = 1;
select id, title from lesson12.posts order by id;

-- Exercise 1
insert into
  lesson12.posts (id, title, views)
values
  (4, 'Learning', 5)
on conflict (id) do nothing;

select title
from lesson12.posts
where 
  id = 4;