CREATE DATABASE mini_chat;
USE mini_chat;
CREATE TABLE `users` (
  `user_id` INT (11) NOT NULL AUTO_INCREMENT,
  `user_name` VARCHAR (30) CHARACTER
  SET utf8 NOT NULL,
  `user_password` VARCHAR (30) CHARACTER
  SET utf8 NOT NULL,
  `user_nickname` VARCHAR (20) CHARACTER
  SET utf8 NOT NULL,
  PRIMARY KEY (`user_id`)
) ENGINE = InnoDB AUTO_INCREMENT = 5 DEFAULT CHARSET = latin1;
INSERT INTO users
VALUES
(0, 'user1', '111111', 'itcast1');
INSERT INTO users
VALUES
(0, 'user2', '111111', 'itcast2');
SELECT
  *
FROM
  users;
#drop database mini_chat;