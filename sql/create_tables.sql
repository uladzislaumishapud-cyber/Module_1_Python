create database students_rooms;

use students_rooms;

drop table students;
drop table rooms;

truncate table students;
delete from rooms;

create table if not exists rooms (
id int primary key,
name VARCHAR(255) not null
);

create table if not exists students(
id int primary key,
birthday datetime not null,
name VARCHAR(255) not null,
room_id int not null,
sex CHAR(1) not null,
constraint fk_room foreign key (room_id) references rooms(id) on delete cascade on update cascade
);

select * from rooms;

select * from students;