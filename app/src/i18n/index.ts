import uiRu from './ui/ru.json';
import uiEn from './ui/en.json';
import sharedRu from './shared/ru.json';
import sharedEn from './shared/en.json';

export type Locale = 'ru' | 'en';
export type Namespace = 'ui' | 'shared';

const catalogs = {
	ru: { ui: uiRu, shared: sharedRu },
	en: { ui: uiEn, shared: sharedEn },
} as const;

export function normalizeLocale(locale: string | undefined | null): Locale {
	if (!locale) return 'ru';
	const base = locale.toLowerCase().split('-')[0];
	return base === 'en' ? 'en' : 'ru';
}

export function getMessages(locale: string | undefined | null) {
	return catalogs[normalizeLocale(locale)];
}

export function t(
	locale: string | undefined | null,
	ns: Namespace,
	key: string,
): string {
	const messages = getMessages(locale)[ns] as Record<string, string>;
	return messages[key] ?? key;
}

export function localePath(locale: string | undefined | null, path: string): string {
	const normalized = path.startsWith('/') ? path : `/${path}`;
	return normalizeLocale(locale) === 'en' ? `/en${normalized}` : normalized;
}
