import { spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const syncScript = join(root, 'scripts', 'sync-starlight-i18n.mjs');

function runSync() {
	const result = spawnSync(process.execPath, [syncScript], {
		cwd: root,
		stdio: 'inherit',
	});
	if (result.status) process.exit(result.status ?? 1);
}

if (!process.env.TOLGEE_API_KEY) {
	console.warn('[i18n] TOLGEE_API_KEY not set — skipping tolgee pull, using committed JSON.');
	runSync();
	process.exit(0);
}

const pull = spawnSync('npx', ['tolgee', 'pull'], {
	cwd: root,
	stdio: 'inherit',
	shell: true,
	env: process.env,
});

if (pull.status) {
	console.warn('[i18n] tolgee pull failed — falling back to committed JSON.');
}

runSync();
