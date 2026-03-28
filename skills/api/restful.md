---
name: RESTful API 设计
description: RESTful API 设计最佳实践
keywords: [api, rest, restful, 接口]
---

# RESTful API 设计

## REST 原则

REST（Representational State Transfer）是一种架构风格，核心原则：

1. **资源**: 一切皆资源
2. **统一接口**: 使用标准 HTTP 方法
3. **无状态**: 每个请求包含所有信息
4. **可缓存**: 响应应可缓存
5. **分层系统**: 客户端无需知道连接到哪个服务器

## HTTP 方法

| 方法 | 用途 | 幂等 | 安全 |
|------|------|------|------|
| GET | 获取资源 | 是 | 是 |
| POST | 创建资源 | 否 | 否 |
| PUT | 全量更新 | 是 | 否 |
| PATCH | 部分更新 | 否 | 否 |
| DELETE | 删除资源 | 是 | 否 |

## URL 设计

### 最佳实践

```
# 好的设计
GET    /users           # 获取用户列表
GET    /users/123       # 获取单个用户
POST   /users           # 创建用户
PUT    /users/123       # 更新用户
DELETE /users/123       # 删除用户
GET    /users/123/orders # 获取用户的订单

# 不好的设计
GET    /getUsers
POST   /createUser
DELETE /deleteUser?id=123
```

### 规则

1. 使用名词复数: `/users` 而非 `/user`
2. 不用动词: 不用 `/getUsers`
3. 层级关系: `/users/123/orders`
4. 过滤参数: `/users?status=active&page=1`

## 状态码

### 成功响应

- `200 OK`: 成功
- `201 Created`: 创建成功
- `204 No Content`: 删除成功

### 客户端错误

- `400 Bad Request`: 请求格式错误
- `401 Unauthorized`: 未认证
- `403 Forbidden`: 无权限
- `404 Not Found`: 资源不存在
- `422 Unprocessable Entity`: 验证失败

### 服务器错误

- `500 Internal Server Error`: 服务器错误
- `503 Service Unavailable`: 服务不可用

## 响应格式

### 成功响应

```json
{
  "data": {
    "id": 123,
    "name": "张三"
  },
  "meta": {
    "timestamp": "2026-03-29T00:00:00Z"
  }
}
```

### 分页响应

```json
{
  "data": [...],
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 100
  }
}
```

### 错误响应

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "邮箱格式不正确",
    "details": [
      {"field": "email", "message": "邮箱格式不正确"}
    ]
  }
}
```