/**
 * Wire shared i18n JSON into API MDX pages (RU root + EN mirror).
 */
import { readFileSync, writeFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const docsRoot = join(root, 'src', 'content', 'docs');
const i18nShared = join(root, 'src', 'i18n', 'shared');

function walk(dir, out = []) {
	for (const name of readdirSync(dir)) {
		const p = join(dir, name);
		if (statSync(p).isDirectory()) walk(p, out);
		else if (name.endsWith('.mdx')) out.push(p);
	}
	return out;
}

const replacements = [
	[
		'### <Icon name="open-book" color="var(--sl-color-accent)" /> Параметры запроса (Query)',
		'### <Icon name="open-book" color="var(--sl-color-accent)" /> {shared.requestParamsQuery}',
	],
	[
		'### <Icon name="open-book" color="var(--sl-color-accent)" /> Параметры запроса (Path)',
		'### <Icon name="open-book" color="var(--sl-color-accent)" /> {shared.requestParamsPath}',
	],
	[
		'### <Icon name="open-book" color="var(--sl-color-accent)" /> Параметры запроса',
		'### <Icon name="open-book" color="var(--sl-color-accent)" /> {shared.requestParams}',
	],
	[
		'### <Icon name="rocket" color="var(--sl-color-accent)" /> Пример использования',
		'### <Icon name="rocket" color="var(--sl-color-accent)" /> {shared.usageExample}',
	],
	[
		'### <Icon name="comment-alt" color="var(--sl-color-accent)" /> Формат ответа',
		'### <Icon name="comment-alt" color="var(--sl-color-accent)" /> {shared.responseFormat}',
	],
	[
		'| Параметр | Тип | Обязательно | Где | Описание |',
		'| {shared.param} | {shared.type} | {shared.required} | {shared.where} | {shared.description} |',
	],
	[
		'| Параметр | Тип | Обязательно | Описание |',
		'| {shared.param} | {shared.type} | {shared.required} | {shared.description} |',
	],
	[
		'| Поле | Тип | Обязательно | Описание |',
		'| {shared.field} | {shared.type} | {shared.required} | {shared.description} |',
	],
];

const importMarker = 'from \'@astrojs/starlight/components\';';

let updated = 0;

for (const file of walk(docsRoot)) {
	const rel = relative(docsRoot, file).replace(/\\/g, '/');
	if (!rel.includes('/api/') && !rel.startsWith('api/')) continue;
	// skip non-api top-level if any
	const isEn = rel.startsWith('en/');
	const locale = isEn ? 'en' : 'ru';
	const sharedPath = join(i18nShared, `${locale}.json`);
	const importPath = relative(dirname(file), sharedPath).replace(/\\/g, '/');
	const importLine = `import shared from '${importPath.startsWith('.') ? importPath : `./${importPath}`}';\n`;

	let content = readFileSync(file, 'utf8');
	if (content.includes('import shared from')) {
		// refresh import path if needed
		content = content.replace(/import shared from '[^']+';\n?/, importLine);
	} else if (content.includes(importMarker)) {
		content = content.replace(importMarker, `${importMarker}\n\n${importLine.trimEnd()}`);
	} else {
		continue;
	}

	for (const [from, to] of replacements) {
		content = content.split(from).join(to);
	}

	writeFileSync(file, content);
	updated++;
}

console.log(`[wire-shared] updated ${updated} API MDX files`);
