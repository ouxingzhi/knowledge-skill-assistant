---
name: Python 基础知识
description: Python 编程基础知识
keywords: [python, 编程, 基础]
---

# Python 基础知识

## 数据类型

### 基本类型

- **int**: 整数，如 `42`
- **float**: 浮点数，如 `3.14`
- **str**: 字符串，如 `"hello"`
- **bool**: 布尔值，`True` 或 `False`
- **None**: 空值

### 容器类型

- **list**: 列表，可变序列 `[1, 2, 3]`
- **tuple**: 元组，不可变序列 `(1, 2, 3)`
- **dict**: 字典，键值对 `{"key": "value"}`
- **set**: 集合，无序不重复 `{1, 2, 3}`

## 控制流

### 条件语句

```python
if condition:
    # do something
elif other_condition:
    # do other thing
else:
    # default
```

### 循环

```python
# for 循环
for item in iterable:
    process(item)

# while 循环
while condition:
    do_something()
```

## 函数

### 定义函数

```python
def function_name(param1, param2="default"):
    """函数文档字符串"""
    return result
```

### Lambda 表达式

```python
square = lambda x: x ** 2
```

## 异常处理

```python
try:
    risky_operation()
except ValueError as e:
    handle_error(e)
finally:
    cleanup()
```