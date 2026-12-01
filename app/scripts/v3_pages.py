# -*- coding: utf-8 -*-
"""Контент страниц V3 API (RU + EN). Используется gen-v3-docs.py."""

D = "**Да**"
N = "Нет"

APP_JSON = """{
  "id": 403,
  "title": "Luna",
  "description": "Та самая стандартная тема Luna из Windows XP.",
  "original_author": "Microsoft",
  "slogan": "Классика жанра. No more.",
  "price": 0,
  "requirements": "**Операционная система:** Windows XP и выше",
  "screenshot_urls": [
    "https://spire.lunastore.app/public/04/69/0469a5710298.png"
  ],
  "developer_site": null,
  "is_demo": false,
  "is_under_dmca": false,
  "icon_url": "https://spire.lunastore.app/public/64/f3/64f33493ebf4.png",
  "user": {
    "id": 1,
    "username": "myslivets",
    "telegram": "myslivets",
    "discord": null,
    "description": "Разработчик LunaStore",
    "website": "https://lunastore.app",
    "openvk": null,
    "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png"
  },
  "version": "1.2",
  "platforms": [
    {"id": 3, "code": "mobile", "name": "Windows 10 Mobile"}
  ],
  "categories": [
    {
      "id": 9,
      "name": "Инструменты",
      "description": "Лучшие инструменты",
      "icon_url": "https://lunastore.app/staticfiles/img/category-icons/util.png",
      "banner_url": null
    }
  ]
}"""

USER_JSON = """{
  "id": 1,
  "username": "myslivets",
  "telegram": "myslivets",
  "discord": null,
  "description": "Разработчик LunaStore",
  "website": "https://lunastore.app",
  "openvk": null,
  "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png"
}"""

CATEGORY_JSON = """{
  "id": 9,
  "name": "Инструменты",
  "description": "Лучшие инструменты",
  "icon_url": "https://lunastore.app/staticfiles/img/category-icons/util.png",
  "banner_url": "https://lunastore.app/staticfiles/img/categorybanner/games.png"
}"""

PLATFORM_JSON = """{
  "id": 3,
  "code": "mobile",
  "name": "Windows 10 Mobile"
}"""

DIST_JSON = """{
  "id": 17,
  "app": 403,
  "version": "1.2",
  "download_url": "https://api.lunastore.app/v3/distributions/17/download/",
  "has_download": true,
  "published": "2026-01-15T12:00:00Z",
  "lunabox_manifest": null,
  "platform": {"id": 3, "code": "mobile", "name": "Windows 10 Mobile"},
  "platforms": [
    {"id": 3, "code": "mobile", "name": "Windows 10 Mobile"}
  ]
}"""

COLLECTION_JSON = """{
  "id": 37,
  "title": "Классика для XP",
  "description": "Подборка тем и утилит",
  "owner": {
    "id": 1,
    "username": "myslivets",
    "telegram": "myslivets",
    "discord": null,
    "description": "Разработчик LunaStore",
    "website": "https://lunastore.app",
    "openvk": null,
    "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png"
  },
  "is_system": false,
  "is_public": true,
  "created_at": "2026-01-10T09:00:00Z",
  "updated_at": "2026-01-15T12:00:00Z",
  "items_count": 12,
  "mosaic_icons": [
    "https://spire.lunastore.app/public/64/f3/64f33493ebf4.png"
  ]
}"""

ME_JSON = """{
  "id": 1,
  "username": "myslivets",
  "description": "Разработчик LunaStore",
  "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png",
  "is_developer": true
}"""

NOTIF_JSON = """{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 68,
      "title": "Твоё приложение опубликовано",
      "content": "Luna теперь доступна в каталоге.",
      "type": "success",
      "created_at": "2026-01-15T12:00:00Z",
      "read_at": null
    }
  ],
  "unread_count": 1
}"""

SUGGEST_JSON = """{
  "apps": [
    {
      "id": 403,
      "title": "Luna",
      "icon_url": "https://spire.lunastore.app/public/64/f3/64f33493ebf4.png"
    }
  ],
  "users": [
    {
      "id": 1,
      "username": "myslivets",
      "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png"
    }
  ]
}"""

BATCH_JSON = """{
  "results": [
    {
      "id": "app",
      "status": 200,
      "body": {"id": 403, "title": "Luna"}
    },
    {
      "id": "builds",
      "status": 200,
      "body": {
        "count": 1,
        "next": null,
        "previous": null,
        "results": [
          {
            "id": 17,
            "download_url": "https://api.lunastore.app/v3/distributions/17/download/"
          }
        ]
      }
    }
  ]
}"""

TOKEN_JSON = """{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}"""

PROBLEM_401 = """{
  "type": "about:blank",
  "title": "Unauthorized",
  "status": 401,
  "detail": "Invalid refresh token.",
  "code": "token_not_valid"
}"""

PROBLEM_503 = """{
  "type": "about:blank",
  "title": "Service Unavailable",
  "status": 503,
  "detail": "Notifications are temporarily unavailable.",
  "code": "notifications_unavailable"
}"""


def list_json(first):
    return '{\n  "count": 1,\n  "next": null,\n  "previous": null,\n  "results": [\n' + first + "\n  ]\n}"


APP_CARD = """    {
      "id": 403,
      "title": "Luna",
      "version": "1.2",
      "icon_url": "https://spire.lunastore.app/public/64/f3/64f33493ebf4.png",
      "user": {"id": 1, "username": "myslivets", "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png"},
      "platforms": [{"id": 3, "code": "mobile", "name": "Windows 10 Mobile"}],
      "categories": [{"id": 9, "name": "Инструменты", "icon_url": "https://lunastore.app/staticfiles/img/category-icons/util.png", "banner_url": null}]
    }"""

DIST_CARD = """    {
      "id": 17,
      "app": 403,
      "version": "1.2",
      "download_url": "https://api.lunastore.app/v3/distributions/17/download/",
      "has_download": true,
      "published": "2026-01-15T12:00:00Z",
      "lunabox_manifest": null,
      "platform": {"id": 3, "code": "mobile", "name": "Windows 10 Mobile"},
      "platforms": [{"id": 3, "code": "mobile", "name": "Windows 10 Mobile"}]
    }"""

PAGE_LIMIT_RU = ("limit", "integer", N, "Размер страницы (по умолчанию `20`, максимум `100`)")
PAGE_OFFSET_RU = ("offset", "integer", N, "Сдвиг выдачи")
PAGE_LIMIT_EN = ("limit", "integer", N, "Page size (default `20`, maximum `100`)")
PAGE_OFFSET_EN = ("offset", "integer", N, "Offset")


def page(rel, method, path, ru, en, resp_json, ru_resp, en_resp, aside_after=None):
    ru = dict(ru, resp_note=ru_resp)
    en = dict(en, resp_note=en_resp)
    if aside_after:
        ru["aside_after"], en["aside_after"] = aside_after
    return {"rel": rel, "method": method, "path": path, "resp_json": resp_json, "ru": ru, "en": en}


PAGES = [
    page(
        "api/v3/apps/list.mdx", "GET", "/v3/apps/",
        {
            "title": "list",
            "desc": "Список приложений каталога с фильтрами и поиском.",
            "intro": "Список опубликованных приложений. Если передать `q`, запрос уходит в Meilisearch, а фильтры применяются к индексу; без `q` это обычная выборка из базы с пагинацией.",
            "tables": [("requestParamsQuery", [
                ("q", "string", N, "Поисковый запрос. Без него метод работает как обычный список"),
                ("category", "integer", N, "ID категории"),
                ("author", "integer", N, "ID пользователя-автора"),
                ("is_free", "boolean", N, "Только бесплатные приложения (`true` / `false`, по умолчанию `false`)"),
                ("platform", "string", N, "Код платформы из `/v3/platforms/`, например `mobile`"),
                PAGE_LIMIT_RU, PAGE_OFFSET_RU,
            ])],
            "example": {"query": [("q", "'luna'", "luna"), ("platform", "'mobile'", "mobile"), ("limit", "1", "1")]},
        },
        {
            "title": "list",
            "desc": "Catalog app list with filters and search.",
            "intro": "Lists published applications. With `q` the request goes to Meilisearch and filters apply to the index; without `q` it is a plain paginated database query.",
            "tables": [("requestParamsQuery", [
                ("q", "string", N, "Search query. Without it the endpoint behaves as a plain list"),
                ("category", "integer", N, "Category ID"),
                ("author", "integer", N, "Author user ID"),
                ("is_free", "boolean", N, "Only free apps (`true` / `false`, default `false`)"),
                ("platform", "string", N, "Platform code from `/v3/platforms/`, e.g. `mobile`"),
                PAGE_LIMIT_EN, PAGE_OFFSET_EN,
            ])],
            "example": {"query": [("q", "'luna'", "luna"), ("platform", "'mobile'", "mobile"), ("limit", "1", "1")]},
        },
        list_json(APP_CARD),
        "Поле `version` — версия последнего опубликованного дистрибутива, `null`, если сборок ещё нет. Приватные приложения в список не попадают.",
        "`version` is the latest published build version, or `null` when the app has no builds yet. Private apps never appear in the list.",
        aside_after=(
            "<Aside type=\"tip\" title=\"Иконки категорий\">\nВ V3 у категории нет спрайтового класса `icon` — только абсолютный `icon_url` или `null`, если PNG для иконки не замаплен. Подробности на странице [categories](/api/v3/categories/retrieve/).\n</Aside>",
            "<Aside type=\"tip\" title=\"Category icons\">\nIn V3 a category has no sprite class `icon` — only an absolute `icon_url`, or `null` when no PNG is mapped. See [categories](/en/api/v3/categories/retrieve/).\n</Aside>",
        ),
    ),
    page(
        "api/v3/apps/retrieve.mdx", "GET", "/v3/apps/{id}/",
        {
            "title": "retrieve",
            "desc": "Карточка одного приложения по ID.",
            "intro": "Карточка приложения. Приватные приложения видны только автору и тем, кому выдан доступ; остальным — `404`. Приложения под DMCA не отдаются никому.",
            "tables": [("requestParamsPath", [("id", "integer", D, "ID приложения")])],
            "example": {},
        },
        {
            "title": "retrieve",
            "desc": "A single application card by ID.",
            "intro": "A single application card. Private apps are visible only to their author and to users granted access; everyone else gets `404`. DMCA-blocked apps are never served.",
            "tables": [("requestParamsPath", [("id", "integer", D, "Application ID")])],
            "example": {},
        },
        APP_JSON,
        "Поля `platforms` и `categories` в V3 добавлены прямо в карточку, поэтому отдельный запрос за категориями не нужен. Ссылки на медиа — абсолютные.",
        "V3 adds `platforms` and `categories` to the card, so no extra request for categories is needed. Media links are absolute.",
    ),
    page(
        "api/v3/apps/distributions.mdx", "GET", "/v3/apps/{id}/distributions/",
        {
            "title": "distributions",
            "desc": "Сборки конкретного приложения.",
            "intro": "Список сборок приложения — то, что нужно для вкладки «Скачать». Отсортирован по дате публикации, свежие сверху.",
            "tables": [
                ("requestParamsPath", [("id", "integer", D, "ID приложения")]),
                ("requestParamsQuery", [PAGE_LIMIT_RU, PAGE_OFFSET_RU]),
            ],
            "example": {},
        },
        {
            "title": "distributions",
            "desc": "Builds of a specific application.",
            "intro": "The app's builds — what a “Download” tab needs. Sorted by publication date, newest first.",
            "tables": [
                ("requestParamsPath", [("id", "integer", D, "Application ID")]),
                ("requestParamsQuery", [PAGE_LIMIT_EN, PAGE_OFFSET_EN]),
            ],
            "example": {},
        },
        list_json(DIST_CARD),
        "Если файл загружен, `download_url` ведёт на эндпоинт скачивания и отвечает `302` на файл. Для сборки без файла `download_url` — `null`, а `has_download` — `false`.",
        "When a file exists, `download_url` points at the download endpoint and answers `302` to the file. For a build without a file `download_url` is `null` and `has_download` is `false`.",
    ),
    page(
        "api/v3/categories/list.mdx", "GET", "/v3/categories/",
        {
            "title": "list",
            "desc": "Список всех категорий инстанса.",
            "intro": "Все категории приложений. Отсортированы по имени.",
            "tables": [("requestParamsQuery", [PAGE_LIMIT_RU, PAGE_OFFSET_RU])],
            "example": {},
        },
        {
            "title": "list",
            "desc": "All categories of the instance.",
            "intro": "Every application category. Sorted by name.",
            "tables": [("requestParamsQuery", [PAGE_LIMIT_EN, PAGE_OFFSET_EN])],
            "example": {},
        },
        list_json("""    {
      "id": 9,
      "name": "Инструменты",
      "description": "Лучшие инструменты",
      "icon_url": "https://lunastore.app/staticfiles/img/category-icons/util.png",
      "banner_url": "https://lunastore.app/staticfiles/img/categorybanner/games.png"
    }"""),
        "Поле `icon` из V2 в V3 убрано: вместо CSS-класса спрайта приходит абсолютный `icon_url`, а если PNG для иконки не замаплен — `null`. `banner_url` — URL баннера или `null`.",
        "V2's `icon` field is gone in V3: instead of a CSS sprite class you get an absolute `icon_url`, or `null` when no PNG is mapped. `banner_url` is the banner URL or `null`.",
    ),
    page(
        "api/v3/categories/retrieve.mdx", "GET", "/v3/categories/{id}/",
        {
            "title": "retrieve",
            "desc": "Одна категория по ID.",
            "intro": "Детали категории: имя, описание, иконка и баннер.",
            "tables": [("requestParamsPath", [("id", "integer", D, "ID категории")])],
            "example": {},
        },
        {
            "title": "retrieve",
            "desc": "A single category by ID.",
            "intro": "Category details: name, description, icon, and banner.",
            "tables": [("requestParamsPath", [("id", "integer", D, "Category ID")])],
            "example": {},
        },
        CATEGORY_JSON,
        "Иконка приходит готовой ссылкой на PNG. Набор известных иконок фиксирован в бэкенде, поэтому у самодельной категории `icon_url` будет `null`.",
        "The icon arrives as a ready PNG link. The known icon set is fixed in the backend, so a hand-made category gets `icon_url: null`.",
    ),
    page(
        "api/v3/categories/apps.mdx", "GET", "/v3/categories/{id}/apps/",
        {
            "title": "apps",
            "desc": "Приложения внутри категории.",
            "intro": "Приложения выбранной категории. Дополнительно можно отфильтровать по платформе — удобно для разделов вроде «Игры для Windows Mobile».",
            "tables": [
                ("requestParamsPath", [("id", "integer", D, "ID категории")]),
                ("requestParamsQuery", [
                    ("platform", "string", N, "Код платформы из `/v3/platforms/`"),
                    PAGE_LIMIT_RU, PAGE_OFFSET_RU,
                ]),
            ],
            "example": {"query": [("platform", "'mobile'", "mobile")]},
        },
        {
            "title": "apps",
            "desc": "Applications inside a category.",
            "intro": "Apps of the chosen category, optionally narrowed to one platform — handy for sections like “Games for Windows Mobile”.",
            "tables": [
                ("requestParamsPath", [("id", "integer", D, "Category ID")]),
                ("requestParamsQuery", [
                    ("platform", "string", N, "Platform code from `/v3/platforms/`"),
                    PAGE_LIMIT_EN, PAGE_OFFSET_EN,
                ]),
            ],
            "example": {"query": [("platform", "'mobile'", "mobile")]},
        },
        list_json(APP_CARD),
        "Формат элементов совпадает с `/v3/apps/`, поэтому один и тот же парсер подойдёт и для каталога, и для категории. Полный набор полей — на странице [apps/list](/api/v3/apps/list/).",
        "Item shape matches `/v3/apps/`, so one parser serves both the catalog and a category. Full field list on [apps/list](/en/api/v3/apps/list/).",
    ),
    page(
        "api/v3/distributions/list.mdx", "GET", "/v3/distributions/",
        {
            "title": "list",
            "desc": "Все сборки инстанса.",
            "intro": "Полный список сборок — чаще для статистики и отладки, чем для интерфейса. Для страницы приложения берите `/v3/apps/{id}/distributions/`.",
            "tables": [("requestParamsQuery", [PAGE_LIMIT_RU, PAGE_OFFSET_RU])],
            "example": {},
        },
        {
            "title": "list",
            "desc": "Every build in the instance.",
            "intro": "The full build list — mostly for stats and debugging rather than UI. For an app page use `/v3/apps/{id}/distributions/`.",
            "tables": [("requestParamsQuery", [PAGE_LIMIT_EN, PAGE_OFFSET_EN])],
            "example": {},
        },
        list_json(DIST_CARD),
        "Поля `link` и `url` из V2 в V3 заменены одним `download_url`. Список отсортирован по приложению, затем по дате публикации.",
        "V2's `link` and `url` are replaced by a single `download_url` in V3. The list is sorted by app, then by publication date.",
    ),
    page(
        "api/v3/distributions/retrieve.mdx", "GET", "/v3/distributions/{id}/",
        {
            "title": "retrieve",
            "desc": "Одна сборка по ID.",
            "intro": "Детали сборки: версия, платформа, манифест Lunabox и ссылка на файл.",
            "tables": [("requestParamsPath", [("id", "integer", D, "ID сборки")])],
            "example": {},
        },
        {
            "title": "retrieve",
            "desc": "A single build by ID.",
            "intro": "Build details: version, platform, Lunabox manifest, and the file link.",
            "tables": [("requestParamsPath", [("id", "integer", D, "Build ID")])],
            "example": {},
        },
        DIST_JSON,
        "Сборки приватных приложений отдаются только тем, у кого есть доступ к приложению. `platform` — основная платформа сборки, `platforms` — все, для которых она подходит.",
        "Builds of private apps are served only to users with access to the app. `platform` is the build's primary platform, `platforms` lists every platform it fits.",
    ),
    page(
        "api/v3/distributions/download.mdx", "GET", "/v3/distributions/{id}/download/",
        {
            "title": "download",
            "desc": "Редирект на файл сборки.",
            "intro": "Отвечает `302` на файл — либо на CDN, либо на локальное хранилище, в зависимости от настроек инстанса. Для приватной сборки передайте bearer-токен.",
            "tables": [("requestParamsPath", [("id", "integer", D, "ID сборки")])],
            "example": {"note": "<Aside type=\"caution\" title=\"Не пересылайте токен\">\nЗаголовок `Authorization` нужен только этому эндпоинту. Следуйте редиректу уже без него, иначе токен уйдёт на файловый хост.\n</Aside>"},
        },
        {
            "title": "download",
            "desc": "Redirect to the build file.",
            "intro": "Answers `302` to the file — either CDN or local storage, depending on instance settings. Send the bearer token for a private build.",
            "tables": [("requestParamsPath", [("id", "integer", D, "Build ID")])],
            "example": {"note": "<Aside type=\"caution\" title=\"Do not forward the token\">\nThe `Authorization` header is only needed for this endpoint. Follow the redirect without it, or the token leaks to the file host.\n</Aside>"},
        },
        DIST_JSON,
        "Тело ответа — не JSON, а редирект: `302` с `Location` на файл. Кэширование отключено (`Cache-Control: no-store`), поэтому повторный запрос снова сходит за ссылкой. Если файла нет — `404`.",
        "The response body is a redirect, not JSON: `302` with `Location` pointing at the file. Caching is off (`Cache-Control: no-store`), so a repeat request fetches the link again. No file means `404`.",
    ),
    page(
        "api/v3/platforms/list.mdx", "GET", "/v3/platforms/",
        {
            "title": "list",
            "desc": "Список платформ.",
            "intro": "Все платформы, на которые размещают приложения. `code` — то, что передаётся в фильтре `platform` у приложений и категорий.",
            "tables": [("requestParamsQuery", [PAGE_LIMIT_RU, PAGE_OFFSET_RU])],
            "example": {},
        },
        {
            "title": "list",
            "desc": "Platform list.",
            "intro": "Every platform apps can target. `code` is what you pass in the `platform` filter for apps and categories.",
            "tables": [("requestParamsQuery", [PAGE_LIMIT_EN, PAGE_OFFSET_EN])],
            "example": {},
        },
        list_json('    {"id": 3, "code": "mobile", "name": "Windows 10 Mobile"}'),
        "Платформы меняются редко, поэтому список можно закешировать на клиенте и не запрашивать каждый раз.",
        "Platforms rarely change, so the client can cache the list instead of fetching it every time.",
    ),
    page(
        "api/v3/platforms/retrieve.mdx", "GET", "/v3/platforms/{id}/",
        {
            "title": "retrieve",
            "desc": "Одна платформа по ID.",
            "intro": "Детали платформы по числовому ID.",
            "tables": [("requestParamsPath", [("id", "integer", D, "ID платформы")])],
            "example": {},
        },
        {
            "title": "retrieve",
            "desc": "A single platform by ID.",
            "intro": "Platform details by numeric ID.",
            "tables": [("requestParamsPath", [("id", "integer", D, "Platform ID")])],
            "example": {},
        },
        PLATFORM_JSON,
        "В карточках приложений и сборок платформа приходит вложенным объектом, поэтому отдельный запрос нужен редко.",
        "App and build cards embed the platform object, so a separate request is rarely needed.",
    ),
    page(
        "api/v3/collections/list.mdx", "GET", "/v3/collections/",
        {
            "title": "list",
            "desc": "Публичные подборки приложений.",
            "intro": "Подборки приложений: публичные видны всем, приватные — только владельцу. С `user_id` можно получить подборки конкретного пользователя.",
            "tables": [("requestParamsQuery", [
                ("user_id", "integer", N, "ID владельца подборки"),
                PAGE_LIMIT_RU, PAGE_OFFSET_RU,
            ])],
            "example": {"query": [("user_id", "1", "1")]},
        },
        {
            "title": "list",
            "desc": "Public app collections.",
            "intro": "App collections: public ones are visible to everyone, private ones only to their owner. `user_id` narrows the list to one user's collections.",
            "tables": [("requestParamsQuery", [
                ("user_id", "integer", N, "Collection owner ID"),
                PAGE_LIMIT_EN, PAGE_OFFSET_EN,
            ])],
            "example": {"query": [("user_id", "1", "1")]},
        },
        list_json("""    {
      "id": 37,
      "title": "Классика для XP",
      "description": "Подборка тем и утилит",
      "owner": {"id": 1, "username": "myslivets", "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png"},
      "is_system": false,
      "is_public": true,
      "created_at": "2026-01-10T09:00:00Z",
      "updated_at": "2026-01-15T12:00:00Z",
      "items_count": 12,
      "mosaic_icons": ["https://spire.lunastore.app/public/64/f3/64f33493ebf4.png"]
    }"""),
        "`items_count` считает только публичные приложения. `mosaic_icons` — до четырёх иконок для превью, свежие сверху.",
        "`items_count` counts public apps only. `mosaic_icons` holds up to four preview icons, newest first.",
    ),
    page(
        "api/v3/collections/retrieve.mdx", "GET", "/v3/collections/{id}/",
        {
            "title": "retrieve",
            "desc": "Одна подборка по ID.",
            "intro": "Детали подборки. Приватную подборку увидит только владелец, остальным — `404`.",
            "tables": [("requestParamsPath", [("id", "integer", D, "ID подборки")])],
            "example": {},
        },
        {
            "title": "retrieve",
            "desc": "A single collection by ID.",
            "intro": "Collection details. A private collection is visible only to its owner; everyone else gets `404`.",
            "tables": [("requestParamsPath", [("id", "integer", D, "Collection ID")])],
            "example": {},
        },
        COLLECTION_JSON,
        "Владелец приходит вложенным объектом пользователя. Список приложений подборки — на странице [collections/apps](/api/v3/collections/apps/).",
        "The owner arrives as an embedded user object. The collection's app list lives on [collections/apps](/en/api/v3/collections/apps/).",
    ),
    page(
        "api/v3/collections/apps.mdx", "GET", "/v3/collections/{id}/apps/",
        {
            "title": "apps",
            "desc": "Приложения внутри подборки.",
            "intro": "Приложения подборки в порядке добавления, свежие сверху.",
            "tables": [
                ("requestParamsPath", [("id", "integer", D, "ID подборки")]),
                ("requestParamsQuery", [PAGE_LIMIT_RU, PAGE_OFFSET_RU]),
            ],
            "example": {},
        },
        {
            "title": "apps",
            "desc": "Applications inside a collection.",
            "intro": "The collection's apps in insertion order, newest first.",
            "tables": [
                ("requestParamsPath", [("id", "integer", D, "Collection ID")]),
                ("requestParamsQuery", [PAGE_LIMIT_EN, PAGE_OFFSET_EN]),
            ],
            "example": {},
        },
        list_json(APP_CARD),
        "Приложения под DMCA и приватные сборки в подборку не попадают. Формат элементов совпадает с каталогом.",
        "DMCA-blocked and private apps never appear in a collection. Item shape matches the catalog.",
    ),
    page(
        "api/v3/users/list.mdx", "GET", "/v3/users/",
        {
            "title": "list",
            "desc": "Список пользователей с поиском.",
            "intro": "Активные пользователи инстанса. С `q` поиск уходит в Meilisearch, без него — обычная пагинированная выборка.",
            "tables": [("requestParamsQuery", [
                ("q", "string", N, "Поисковый запрос по имени пользователя"),
                PAGE_LIMIT_RU, PAGE_OFFSET_RU,
            ])],
            "example": {"query": [("q", "'myslivets'", "myslivets")]},
        },
        {
            "title": "list",
            "desc": "User list with search.",
            "intro": "Active users of the instance. With `q` the search goes to Meilisearch; without it you get a plain paginated list.",
            "tables": [("requestParamsQuery", [
                ("q", "string", N, "Username search query"),
                PAGE_LIMIT_EN, PAGE_OFFSET_EN,
            ])],
            "example": {"query": [("q", "'myslivets'", "myslivets")]},
        },
        list_json("""    {
      "id": 1,
      "username": "myslivets",
      "telegram": "myslivets",
      "discord": null,
      "description": "Разработчик LunaStore",
      "website": "https://lunastore.app",
      "openvk": null,
      "avatar_url": "https://spire.lunastore.app/public/4c/d9/4cd9a4db.png"
    }"""),
        "Заблокированные пользователи в выдачу не попадают. Контакты приходят как есть: `null`, если пользователь их не заполнил.",
        "Blocked users are excluded. Contact fields come as stored: `null` when the user left them empty.",
    ),
    page(
        "api/v3/users/retrieve.mdx", "GET", "/v3/users/{id}/",
        {
            "title": "retrieve",
            "desc": "Публичный профиль пользователя.",
            "intro": "Публичный профиль: имя, описание, контакты и аватар.",
            "tables": [("requestParamsPath", [("id", "integer", D, "ID пользователя")])],
            "example": {},
        },
        {
            "title": "retrieve",
            "desc": "A user's public profile.",
            "intro": "Public profile: username, description, contacts, and avatar.",
            "tables": [("requestParamsPath", [("id", "integer", D, "User ID")])],
            "example": {},
        },
        USER_JSON,
        "Приватные данные (e-mail, настройки) в ответ не входят. Свой расширенный профиль берите через [me](/api/v3/me/).",
        "Private data (email, settings) is not part of the response. For your own extended profile use [me](/en/api/v3/me/).",
    ),
    page(
        "api/v3/search/suggestions.mdx", "GET", "/v3/search/suggestions/",
        {
            "title": "suggestions",
            "desc": "Подсказки для строки поиска.",
            "intro": "Лёгкий typeahead: приложения и пользователи одним ответом. Для полной выдачи используйте `/v3/apps/?q=` и `/v3/users/?q=`.",
            "tables": [("requestParamsQuery", [
                ("q", "string", D, "Строка запроса (может быть пустой)"),
                ("limit", "integer", N, "Сколько подсказок на каждую группу (по умолчанию `8`, максимум `20`)"),
                ("type", "string", N, "`all`, `apps` или `users` (по умолчанию `all`)"),
            ])],
            "example": {"query": [("q", "'lun'", "lun"), ("limit", "4", "4")]},
        },
        {
            "title": "suggestions",
            "desc": "Typeahead suggestions for the search box.",
            "intro": "Lightweight typeahead: apps and users in one response. For full results use `/v3/apps/?q=` and `/v3/users/?q=`.",
            "tables": [("requestParamsQuery", [
                ("q", "string", D, "Query string (may be empty)"),
                ("limit", "integer", N, "Suggestions per group (default `8`, maximum `20`)"),
                ("type", "string", N, "`all`, `apps`, or `users` (default `all`)"),
            ])],
            "example": {"query": [("q", "'lun'", "lun"), ("limit", "4", "4")]},
        },
        SUGGEST_JSON,
        "Слишком короткий запрос возвращает пустые массивы, а не ошибку — так удобнее дёргать метод на каждый ввод. При недоступном Meilisearch придёт `503` с `code: \"search_unavailable\"`.",
        "A too-short query returns empty arrays rather than an error, which makes per-keystroke calls cheap. If Meilisearch is down you get `503` with `code: \"search_unavailable\"`.",
    ),
    page(
        "api/v3/me.mdx", "GET", "/v3/me/",
        {
            "title": "me",
            "desc": "Профиль текущего пользователя.",
            "intro": "Свой профиль по bearer-токену. В отличие от `/v3/users/{id}/`, здесь есть флаг разработчика и нет чужих данных.",
            "tables": [],
            "example": {},
        },
        {
            "title": "me",
            "desc": "The current user's profile.",
            "intro": "Your own profile from the bearer token. Unlike `/v3/users/{id}/` it includes the developer flag and no one else's data.",
            "tables": [],
            "example": {},
        },
        ME_JSON,
        "Ответ всегда отдаётся с `Cache-Control: no-store`. `is_developer` — состоит ли пользователь в группе разработчиков.",
        "The response always carries `Cache-Control: no-store`. `is_developer` tells whether the user belongs to the developers group.",
    ),
    page(
        "api/v3/me/notifications.mdx", "GET", "/v3/me/notifications/",
        {
            "title": "notifications",
            "desc": "Уведомления пользователя.",
            "intro": "Входящие уведомления напрямую по bearer-токену — без отдельного токена LunaSpire, как было в V2.",
            "tables": [("requestParamsQuery", [
                ("page", "integer", N, "Номер страницы, начиная с `1` (по умолчанию `1`)"),
                ("limit", "integer", N, "Размер страницы (по умолчанию `20`, максимум `100`)"),
            ])],
            "example": {"query": [("page", "1", "1"), ("limit", "20", "20")]},
        },
        {
            "title": "notifications",
            "desc": "The user's notifications.",
            "intro": "Inbox straight from the bearer token — no separate LunaSpire token as in V2.",
            "tables": [("requestParamsQuery", [
                ("page", "integer", N, "Page number starting at `1` (default `1`)"),
                ("limit", "integer", N, "Page size (default `20`, maximum `100`)"),
            ])],
            "example": {"query": [("page", "1", "1"), ("limit", "20", "20")]},
        },
        NOTIF_JSON,
        "Пагинация здесь постраничная, а не `limit`/`offset`: `next` и `previous` уже содержат `page` и `limit`. Уведомление без `read_at` считается непрочитанным, `unread_count` — счётчик по всем страницам.",
        "Pagination here is page-based rather than `limit`/`offset`: `next` and `previous` already carry `page` and `limit`. A notification without `read_at` is unread, and `unread_count` covers all pages.",
        aside_after=(
            "<Aside type=\"caution\" title=\"Лимиты и недоступность\">\n`429` — сработал лимит LunaSpire, ждите `Retry-After`. `503` с `code: \"notifications_unavailable\"` — сервис временно недоступен, повторите позже.\n</Aside>",
            "<Aside type=\"caution\" title=\"Limits and outages\">\n`429` means the LunaSpire limit tripped; wait for `Retry-After`. `503` with `code: \"notifications_unavailable\"` means the service is temporarily down — retry later.\n</Aside>",
        ),
    ),
    page(
        "api/v3/me/notifications-read.mdx", "POST", "/v3/me/notifications/mark-all-read/",
        {
            "title": "mark-all-read",
            "desc": "Отметить все уведомления прочитанными.",
            "intro": "Помечает всю входящую пачку прочитанной. Тело не нужно, успех — `204` без тела.",
            "tables": [],
            "example": {},
        },
        {
            "title": "mark-all-read",
            "desc": "Mark every notification as read.",
            "intro": "Marks the whole inbox read. No body needed; success is `204` with no body.",
            "tables": [],
            "example": {},
        },
        PROBLEM_503,
        "Успешный ответ тела не содержит — `204`. Ошибки те же, что у списка уведомлений: `429` с `Retry-After` и `503`.",
        "A successful response has no body — `204`. Errors match the notifications list: `429` with `Retry-After`, and `503`.",
    ),
    page(
        "api/v3/batch.mdx", "POST", "/v3/batch/",
        {
            "title": "batch",
            "desc": "Пакетное выполнение read-операций каталога.",
            "intro": "Пакет из нескольких чтений за один HTTP-запрос. Операции задаются `operationId` из OpenAPI, ответ — массив с HTTP-статусом на каждый элемент. В отличие от `execute` из V2, ошибка одного элемента не ломает остальные и приходит в формате problem+json.",
            "tables": [("requestBodyParams", [("requests", "array", D, "От 1 до 25 операций")])],
            "example": {"body": '{\n    "requests": [\n      {"id": "app", "operation": "v3_apps_retrieve", "params": {"pk": 403}},\n      {"id": "builds", "operation": "v3_apps_distributions_list", "params": {"pk": 403}}\n    ]\n  }'},
            "extra": "#### Структура элемента `requests`\n\n| Поле | Тип | Обязательно | Описание |\n| :--- | :--- | :--- | :--- |\n| `id` | `string` | **Да** | Произвольный идентификатор, уникальный внутри пакета (до 64 символов) |\n| `operation` | `string` | **Да** | `operationId` операции из OpenAPI |\n| `params` | `object` | Нет | До 16 скалярных параметров: строки, целые числа, булевы |\n\n#### Доступные операции\n\n| `operation` | Что делает |\n| :--- | :--- |\n| `v3_apps_list` | Список приложений (можно с `q`) |\n| `v3_apps_retrieve` | Карточка приложения (`pk`) |\n| `v3_apps_distributions_list` | Сборки приложения (`pk`) |\n| `v3_categories_list` / `v3_categories_retrieve` | Категории |\n| `v3_categories_apps_list` | Приложения категории (`pk`) |\n| `v3_collections_list` / `v3_collections_retrieve` | Подборки |\n| `v3_collections_apps_list` | Приложения подборки (`pk`) |\n| `v3_distributions_list` / `v3_distributions_retrieve` | Сборки |\n| `v3_platforms_list` / `v3_platforms_retrieve` | Платформы |\n| `v3_users_list` | Пользователи (можно с `q`) |\n| `v3_users_retrieve` | Профиль (`pk`) |\n| `v3_search_suggestions_retrieve` | Подсказки поиска (`q`) |\n\nАккаунт, токены, скачивание и любые записи в пакет не входят — для них есть прямые маршруты.",
        },
        {
            "title": "batch",
            "desc": "Batch execution of catalog read operations.",
            "intro": "Several reads in one HTTP request. Operations are addressed by their OpenAPI `operationId`, and the response is an array with an HTTP status per item. Unlike V2 `execute`, one failing item does not break the rest and comes back as problem+json.",
            "tables": [("requestBodyParams", [("requests", "array", D, "1 to 25 operations")])],
            "example": {"body": '{\n    "requests": [\n      {"id": "app", "operation": "v3_apps_retrieve", "params": {"pk": 403}},\n      {"id": "builds", "operation": "v3_apps_distributions_list", "params": {"pk": 403}}\n    ]\n  }'},
            "extra": "#### Shape of a `requests` item\n\n| Field | Type | Required | Description |\n| :--- | :--- | :--- | :--- |\n| `id` | `string` | **Yes** | Any identifier, unique within the batch (up to 64 chars) |\n| `operation` | `string` | **Yes** | `operationId` of an OpenAPI operation |\n| `params` | `object` | No | Up to 16 scalar params: strings, integers, booleans |\n\n#### Available operations\n\n| `operation` | What it does |\n| :--- | :--- |\n| `v3_apps_list` | App list (optionally with `q`) |\n| `v3_apps_retrieve` | App card (`pk`) |\n| `v3_apps_distributions_list` | App builds (`pk`) |\n| `v3_categories_list` / `v3_categories_retrieve` | Categories |\n| `v3_categories_apps_list` | Apps in a category (`pk`) |\n| `v3_collections_list` / `v3_collections_retrieve` | Collections |\n| `v3_collections_apps_list` | Apps in a collection (`pk`) |\n| `v3_distributions_list` / `v3_distributions_retrieve` | Builds |\n| `v3_platforms_list` / `v3_platforms_retrieve` | Platforms |\n| `v3_users_list` | Users (optionally with `q`) |\n| `v3_users_retrieve` | Profile (`pk`) |\n| `v3_search_suggestions_retrieve` | Search suggestions (`q`) |\n\nAccount, tokens, downloads, and any writes are not part of batch — they have direct routes.",
        },
        BATCH_JSON,
        "Внешний HTTP-статус — `200`, даже если отдельные элементы упали: смотрите `status` каждого результата. `body` — либо нормальный ответ операции, либо problem+json.",
        "The outer HTTP status is `200` even when some items fail: inspect each result's `status`. `body` is either the operation's normal response or a problem+json object.",
        aside_after=(
            "<Aside type=\"caution\" title=\"Лимиты\">\nТело — до 64 КиБ (`413`, `batch_too_large`). До 25 операций, из них не больше двух различных поисковых (`400`, `batch_search_limit`). Пакет целиком укладывается в ограниченное время: не успевшие операции вернут `503` с `code: \"batch_timeout\"`. Каждая операция считается в общий лимит запросов.\n</Aside>",
            "<Aside type=\"caution\" title=\"Limits\">\nBody up to 64 KiB (`413`, `batch_too_large`). Up to 25 operations, of which at most two distinct searches (`400`, `batch_search_limit`). The whole batch has a time budget: operations that miss it return `503` with `code: \"batch_timeout\"`. Every operation counts toward the request limit.\n</Aside>",
        ),
    ),
    page(
        "api/v3/health.mdx", "GET", "/v3/health/",
        {
            "title": "health",
            "desc": "Проверка доступности инстанса.",
            "intro": "Самый дешёвый эндпоинт: без авторизации и без троттлинга, поэтому подходит для аптайм-мониторинга. Замена V1 `service/heartbeat/`.",
            "tables": [],
            "example": {},
        },
        {
            "title": "health",
            "desc": "Instance availability check.",
            "intro": "The cheapest endpoint: no auth, no throttling, so it fits uptime monitoring. Replaces V1 `service/heartbeat/`.",
            "tables": [],
            "example": {},
        },
        '{\n  "status": "ok"\n}',
        "Отдаёт только `status`. Временной метки и версии, как в V2 `heartbeat`, здесь нет — за версией идите в `/schema/v3/`.",
        "Returns `status` only. There is no timestamp or version as in V2 `heartbeat` — check `/schema/v3/` for the version.",
    ),
    page(
        "api/v3/auth/token.mdx", "POST", "/v3/auth/token/",
        {
            "title": "token",
            "desc": "Получение пары JWT-токенов.",
            "intro": "Логин по логину и паролю. Возвращает `access` (24 часа) и `refresh` (7 дней).",
            "tables": [("requestBodyParams", [
                ("username", "string", D, "Логин"),
                ("password", "string", D, "Пароль"),
                ("totp_code", "string", N, "Код 2FA, если он включён у аккаунта"),
            ])],
            "example": {"body": '{\n    "username": "your_login",\n    "password": "your_password"\n  }'},
        },
        {
            "title": "token",
            "desc": "Obtain a JWT token pair.",
            "intro": "Username and password login. Returns `access` (24 hours) and `refresh` (7 days).",
            "tables": [("requestBodyParams", [
                ("username", "string", D, "Username"),
                ("password", "string", D, "Password"),
                ("totp_code", "string", N, "2FA code when the account has it enabled"),
            ])],
            "example": {"body": '{\n    "username": "your_login",\n    "password": "your_password"\n  }'},
        },
        TOKEN_JSON,
        "Ответ не кэшируется. Если у аккаунта включена 2FA, первый запрос вернёт `401` с `code: \"luna_4000\"`, а неверный код — `401` с `luna_4001`. Повторите запрос с `totp_code`.",
        "The response is never cached. If the account uses 2FA, the first request returns `401` with `code: \"luna_4000\"`, and a wrong code gives `401` with `luna_4001`. Repeat the request with `totp_code`.",
    ),
    page(
        "api/v3/auth/token-refresh.mdx", "POST", "/v3/auth/token/refresh/",
        {
            "title": "token/refresh",
            "desc": "Обновление пары токенов.",
            "intro": "Меняет `refresh` на новую пару. Старый `refresh` после этого недействителен — сохраняйте оба новых значения.",
            "tables": [("requestBodyParams", [("refresh", "string", D, "Текущий refresh-токен")])],
            "example": {"body": '{\n    "refresh": "<твой_refresh_токен>"\n  }'},
        },
        {
            "title": "token/refresh",
            "desc": "Rotate the token pair.",
            "intro": "Exchanges `refresh` for a new pair. The old `refresh` stops working, so store both new values.",
            "tables": [("requestBodyParams", [("refresh", "string", D, "Current refresh token")])],
            "example": {"body": '{\n    "refresh": "<your_refresh_token>"\n  }'},
        },
        TOKEN_JSON,
        "Просроченный или уже использованный `refresh` даёт `401` с `code: \"token_not_valid\"` — тогда нужен повторный логин.",
        "An expired or already used `refresh` yields `401` with `code: \"token_not_valid\"`, which means a fresh login is required.",
    ),
    page(
        "api/v3/auth/token-revoke.mdx", "POST", "/v3/auth/token/revoke/",
        {
            "title": "token/revoke",
            "desc": "Завершение сессии.",
            "intro": "Гасит сессию: и `refresh`, и выданный с ним `access` перестают работать. Заголовок авторизации не нужен — достаточно самого `refresh` в теле.",
            "tables": [("requestBodyParams", [("refresh", "string", D, "Refresh-токен завершаемой сессии")])],
            "example": {"body": '{\n    "refresh": "<твой_refresh_токен>"\n  }'},
        },
        {
            "title": "token/revoke",
            "desc": "End a session.",
            "intro": "Kills the session: both the `refresh` and the `access` issued with it stop working. No authorization header needed — the `refresh` in the body is enough.",
            "tables": [("requestBodyParams", [("refresh", "string", D, "Refresh token of the session to end")])],
            "example": {"body": '{\n    "refresh": "<your_refresh_token>"\n  }'},
        },
        PROBLEM_401,
        "Успех — `204` без тела. Невалидный или уже отозванный токен даёт `401` с `code: \"token_not_valid\"`.",
        "Success is `204` with no body. An invalid or already revoked token gives `401` with `code: \"token_not_valid\"`.",
    ),
]
