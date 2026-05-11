import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const url = process.env.SUPABASE_URL;
const key = process.env.SUPABASE_SERVICE_ROLE_KEY;

if (!url || !key) {
  console.error('Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY');
  process.exit(1);
}

const workspace = process.cwd();
const memoryDir = join(workspace, 'memory');

const docs = [];

if (existsSync(join(workspace, 'MEMORY.md'))) {
  docs.push({
    memory_type: 'long_term',
    title: 'MEMORY.md',
    content: readFileSync(join(workspace, 'MEMORY.md'), 'utf8'),
    source_file: 'MEMORY.md',
    tags: ['memory', 'long-term']
  });
}

if (existsSync(memoryDir)) {
  for (const file of readdirSync(memoryDir)) {
    if (!file.endsWith('.md')) continue;
    const full = join(memoryDir, file);
    docs.push({
      memory_type: 'daily',
      memory_date: file.replace('.md', ''),
      title: file,
      content: readFileSync(full, 'utf8'),
      source_file: `memory/${file}`,
      tags: ['memory', 'daily']
    });
  }
}

for (const doc of docs) {
  await fetch(`${url}/rest/v1/memory_entries?source_file=eq.${encodeURIComponent(doc.source_file)}`, {
    method: 'DELETE',
    headers: {
      apikey: key,
      Authorization: `Bearer ${key}`
    }
  });

  const res = await fetch(`${url}/rest/v1/memory_entries`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      apikey: key,
      Authorization: `Bearer ${key}`,
      Prefer: 'return=minimal'
    },
    body: JSON.stringify(doc)
  });

  if (!res.ok) {
    const text = await res.text();
    console.error(`Failed for ${doc.source_file}:`, text);
    process.exit(1);
  }
}

console.log(`Synced ${docs.length} memory documents to Supabase.`);
