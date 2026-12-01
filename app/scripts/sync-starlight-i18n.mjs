/**
 * After `tolgee pull`, copy the starlight namespace into Starlight's i18n collection.
 * Run automatically from npm scripts so content/i18n stays in sync with Tolgee.
 */
import { copyFileSync, existsSync, mkdirSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const sourceDir = join(root, 'src', 'i18n', 'starlight');
const targetDir = join(root, 'src', 'content', 'i18n');

if (!existsSync(sourceDir)) {
	console.warn('[i18n:sync] No src/i18n/starlight directory; skip.');
	process.exit(0);
}

mkdirSync(targetDir, { recursive: true });

for (const file of readdirSync(sourceDir)) {
	if (!file.endsWith('.json')) continue;
	copyFileSync(join(sourceDir, file), join(targetDir, file));
	console.log(`[i18n:sync] ${file} → src/content/i18n/${file}`);
}
