// @ts-check
import { defineConfig } from "astro/config";
import starlight from "@astrojs/starlight";
import tailwindcss from "@tailwindcss/vite";
import { ion } from "starlight-ion-theme";

// https://astro.build/config
export default defineConfig({
    redirects: {
        "/api": "/api/v3/",
        "/en/api": "/en/api/v3/",
    },
    integrations: [
        starlight({
            title: "LunaStore Docs",
            defaultLocale: "root",
            locales: {
                root: {
                    label: "Русский",
                    lang: "ru",
                },
                en: {
                    label: "English",
                    lang: "en",
                },
            },
            logo: {
                src: "./src/assets/logo.svg",
                replacesTitle: false,
            },
            social: [
                {
                    icon: "github",
                    label: "GitHub",
                    href: "https://github.com/DanielMTeam/lunastore",
                },
                {
                    icon: "telegram",
                    label: "Telegram",
                    href: "https://t.me/lunastore_official",
                },
            ],
            // our custom sidebar
            components: {
                Sidebar: "./src/components/CustomSidebar.astro",
            },
            plugins: [
                ion({
                    icons: {
                        iconDir: "./src/icons",
                    },
                }),
            ],
            // menu (folders only)
            sidebar: [
                {
                    label: "Начало работы",
                    translations: { en: "Getting started" },
                    items: [
                        {
                            label: "Установка",
                            translations: { en: "Installation" },
                            slug: "getting-started/installation",
                        },
                        {
                            label: "Конфигурация",
                            translations: { en: "Configuration" },
                            slug: "getting-started/configuration",
                        },
                    ],
                },
                {
                    label: "V3 API (Актуальное)",
                    translations: { en: "V3 API (Current)" },
                    items: [
                        {
                            label: "Введение",
                            translations: { en: "Introduction" },
                            slug: "api/v3",
                        },
                        {
                            label: "Пакетные запросы",
                            translations: { en: "Batch requests" },
                            items: [
                                {
                                    label: "batch",
                                    slug: "api/v3/batch",
                                    badge: { text: "POST", variant: "success" },
                                },
                            ],
                        },
                        {
                            label: "Приложения",
                            translations: { en: "Apps" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/v3/apps/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/v3/apps/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "distributions",
                                    slug: "api/v3/apps/distributions",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Категории",
                            translations: { en: "Categories" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/v3/categories/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/v3/categories/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "apps",
                                    slug: "api/v3/categories/apps",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Дистрибутивы",
                            translations: { en: "Distributions" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/v3/distributions/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/v3/distributions/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "download",
                                    slug: "api/v3/distributions/download",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Платформы",
                            translations: { en: "Platforms" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/v3/platforms/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/v3/platforms/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Коллекции",
                            translations: { en: "Collections" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/v3/collections/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/v3/collections/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "apps",
                                    slug: "api/v3/collections/apps",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Пользователи",
                            translations: { en: "Users" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/v3/users/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/v3/users/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Поиск",
                            translations: { en: "Search" },
                            items: [
                                {
                                    label: "suggestions",
                                    slug: "api/v3/search/suggestions",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Аккаунт",
                            translations: { en: "Account" },
                            items: [
                                {
                                    label: "me",
                                    slug: "api/v3/me",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "notifications",
                                    slug: "api/v3/me/notifications",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "mark-all-read",
                                    slug: "api/v3/me/notifications-read",
                                    badge: { text: "POST", variant: "success" },
                                },
                            ],
                        },
                        {
                            label: "Служебные",
                            translations: { en: "Service" },
                            items: [
                                {
                                    label: "health",
                                    slug: "api/v3/health",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Авторизация",
                            translations: { en: "Authentication" },
                            items: [
                                {
                                    label: "token",
                                    slug: "api/v3/auth/token",
                                    badge: { text: "POST", variant: "success" },
                                },
                                {
                                    label: "token/refresh",
                                    slug: "api/v3/auth/token-refresh",
                                    badge: { text: "POST", variant: "success" },
                                },
                                {
                                    label: "token/revoke",
                                    slug: "api/v3/auth/token-revoke",
                                    badge: { text: "POST", variant: "success" },
                                },
                            ],
                        },
                        {
                            label: "Миграция",
                            translations: { en: "Migration" },
                            items: [
                                {
                                    label: "Переход с V2",
                                    translations: { en: "From V2" },
                                    slug: "api/v2-to-v3",
                                },
                                {
                                    label: "Переход с V1",
                                    translations: { en: "From V1" },
                                    slug: "api/v1-to-v3",
                                },
                            ],
                        },
                    ],
                },
                {
                    label: "V2 API (Устаревшее)",
                    translations: { en: "V2 API (Maintained)" },
                    items: [
                        {
                            label: "Введение",
                            translations: { en: "Introduction" },
                            slug: "api/v2",
                        },
                        {
                            label: "Пакетные запросы",
                            translations: { en: "Batch requests" },
                            items: [
                                {
                                    label: "execute",
                                    slug: "api/execute",
                                    badge: { text: "POST", variant: "success" },
                                },
                            ],
                        },
                        {
                            label: "Приложения",
                            translations: { en: "Apps" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/marketplace/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/marketplace/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "search",
                                    slug: "api/marketplace/search",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Дистрибутивы",
                            translations: { en: "Distributions" },
                            items: [
                                {
                                    label: "by_app",
                                    slug: "api/distribution/by_app",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/distribution/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "list",
                                    slug: "api/distribution/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Категории",
                            translations: { en: "Categories" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/category/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/category/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "apps",
                                    slug: "api/category/apps",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Коллекции",
                            translations: { en: "Collections" },
                            items: [
                                {
                                    label: "list",
                                    slug: "api/collection/list",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "retrieve",
                                    slug: "api/collection/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "apps",
                                    slug: "api/collection/apps",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "by_user",
                                    slug: "api/collection/by_user",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Пользователи",
                            translations: { en: "Users" },
                            items: [
                                {
                                    label: "retrieve",
                                    slug: "api/user/retrieve",
                                    badge: { text: "GET", variant: "note" },
                                },
                                {
                                    label: "search",
                                    slug: "api/user/search",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                        {
                            label: "Поиск",
                            translations: { en: "Search" },
                            items: [
                                {
                                    label: "suggest",
                                    slug: "api/search/suggest",
                                    badge: { text: "GET", variant: "note" },
                                },
                            ],
                        },
                    ],
                },
            ],
            customCss: [
                "@fontsource-variable/inter",
                "@fontsource-variable/space-grotesk/index.css",
                "@fontsource/space-mono/400.css",
                "@fontsource/space-mono/700.css",
                "./src/styles/global.css",
            ],
        }),
    ],
    vite: {
        server: {
            allowedHosts: ["dev-docs.lunastore.app"],
        },
        plugins: [tailwindcss()],
    },
});
