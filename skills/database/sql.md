---
name: SQL 查询基础
description: SQL 数据库查询基础知识
keywords: [sql, database, 数据库, 查询]
---

# SQL 查询基础

## 基本查询

### SELECT

```sql
-- 查询所有列
SELECT * FROM users;

-- 查询指定列
SELECT name, email FROM users;

-- 别名
SELECT name AS 用户名 FROM users;
```

### WHERE 条件

```sql
SELECT * FROM users WHERE age > 18;
SELECT * FROM users WHERE name = '张三';
SELECT * FROM users WHERE age BETWEEN 18 AND 30;
SELECT * FROM users WHERE name IN ('张三', '李四');
SELECT * FROM users WHERE name LIKE '%张%';
```

### 排序和分页

```sql
-- 排序
SELECT * FROM users ORDER BY age DESC;

-- 分页
SELECT * FROM users LIMIT 10 OFFSET 0;
SELECT * FROM users LIMIT 10 OFFSET 10;  -- 第2页
```

## 聚合函数

```sql
SELECT COUNT(*) FROM users;
SELECT AVG(age) FROM users;
SELECT MAX(age), MIN(age) FROM users;
SELECT SUM(salary) FROM employees;

-- GROUP BY
SELECT department, COUNT(*) 
FROM employees 
GROUP BY department;

-- HAVING
SELECT department, COUNT(*) 
FROM employees 
GROUP BY department 
HAVING COUNT(*) > 5;
```

## 连接查询

### INNER JOIN

```sql
SELECT u.name, o.order_id
FROM users u
INNER JOIN orders o ON u.id = o.user_id;
```

### LEFT JOIN

```sql
SELECT u.name, o.order_id
FROM users u
LEFT JOIN orders o ON u.id = o.user_id;
```

## 子查询

```sql
-- 标量子查询
SELECT * FROM users 
WHERE age > (SELECT AVG(age) FROM users);

-- IN 子查询
SELECT * FROM orders 
WHERE user_id IN (SELECT id FROM users WHERE status = 'active');
```

## 插入、更新、删除

### INSERT

```sql
INSERT INTO users (name, email) VALUES ('张三', 'zhangsan@example.com');
INSERT INTO users (name, email) VALUES 
    ('张三', 'zhangsan@example.com'),
    ('李四', 'lisi@example.com');
```

### UPDATE

```sql
UPDATE users SET name = '新名字' WHERE id = 1;
UPDATE users SET status = 'inactive', updated_at = NOW() WHERE age > 60;
```

### DELETE

```sql
DELETE FROM users WHERE id = 1;
DELETE FROM users WHERE status = 'deleted';
```