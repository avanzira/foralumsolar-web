#!/usr/bin/env node
// Build all static pages and sitemap together to avoid stale search metadata.
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
execFileSync('python3', [fileURLToPath(new URL('./build-site.py', import.meta.url))], { stdio: 'inherit' });
