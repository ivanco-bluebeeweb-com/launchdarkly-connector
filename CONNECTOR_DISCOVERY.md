# LaunchDarkly Connector — Discovery

**Vendor:** LaunchDarkly (https://launchdarkly.com)  
**API Base URL:** `https://app.launchdarkly.com/api/v2`  
**Authentication:** API Access Token (Authorization: <token>)

## Архитектура API
- **Ключевые сущности:** проекты (/projects), фиче-флаги (/flags/{projectKey}), окружения (/environments), сегменты пользователей (/segments)
- **Формат обмена данными:** JSON / HTTPS REST.
- **Обработка ошибок:** Стандартные HTTP-коды (400, 401, 403, 404, 429, 500) с типизацией ответа.
- **Тестовая точка проверки подключения:** `GET /api/v2/projects`.
