// Copies the built site into www/, the folder Capacitor packs into the iOS and Android apps.
import { cpSync, rmSync, mkdirSync } from 'node:fs';
rmSync('www', { recursive: true, force: true }); mkdirSync('www');
for (const f of ['index.html', 'manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-192.png', 'icon-512.png']) cpSync(f, `www/${f}`);
console.log('www/ ready');
