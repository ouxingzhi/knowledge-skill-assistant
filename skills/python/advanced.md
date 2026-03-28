---
name: Python 高级特性
description: Python 高级编程技巧和特性
keywords: [python, 高级, 装饰器, 生成器, 迭代器]
---

# Python 高级特性

## 装饰器

装饰器是修改函数行为的强大工具。

### 基本装饰器

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("函数调用前")
        result = func(*args, **kwargs)
        print("函数调用后")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")
```

### 带参数的装饰器

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def greet(name):
    print(f"Hi, {name}!")
```

## 生成器

生成器是惰性计算的迭代器。

### 使用 yield

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for i in countdown(5):
    print(i)  # 5, 4, 3, 2, 1
```

### 生成器表达式

```python
squares = (x**2 for x in range(10))
```

## 上下文管理器

### 使用 with 语句

```python
with open('file.txt', 'r') as f:
    content = f.read()
```

### 自定义上下文管理器

```python
from contextlib import contextmanager

@contextmanager
def timer():
    import time
    start = time.time()
    yield
    print(f"耗时: {time.time() - start}秒")

with timer():
    do_something_slow()
```

## 异步编程

### async/await

```python
import asyncio

async def fetch_data(url):
    await asyncio.sleep(1)  # 模拟网络请求
    return f"Data from {url}"

async def main():
    result = await fetch_data("https://example.com")
    print(result)

asyncio.run(main())
```

### 并发执行

```python
async def fetch_all(urls):
    tasks = [fetch_data(url) for url in urls]
    return await asyncio.gather(*tasks)
```