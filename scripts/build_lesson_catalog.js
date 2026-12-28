// Merge the lesson voicings into a full web catalog. This only writes a file.
// The web importer replaces the whole active bundle, so pass the complete
// approved catalog as BASE and rehearse the import on a disposable database.
//
//   node scripts/build_lesson_catalog.js BASE.json OUT.json NEW_BUNDLE_VERSION
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const [basePath, outPath, version] = process.argv.slice(2);
assert(basePath && outPath && version, 'Usage: node scripts/build_lesson_catalog.js BASE.json OUT.json NEW_BUNDLE_VERSION');
const read = p => JSON.parse(fs.readFileSync(p, 'utf8'));
const base = read(basePath);
const lessons = read(path.join(__dirname, '..', 'references', 'lesson-voicings-ted-greene.json'));
assert.notEqual(base.manifest.bundle_version, version, 'Set a new bundle version');
const rows = lessons.voicings.map(({ source, ...row }) => row);
const voicings = [...base.voicings, ...rows];
assert.equal(new Set(voicings.map(v => v.id)).size, voicings.length, 'Duplicate voicing id');
const manifest = { ...base.manifest, bundle_version: version, plugin_commit_sha: null, built_at: null,
    total_voicings: voicings.length };
fs.writeFileSync(outPath, JSON.stringify({ ...base, manifest, voicings }, null, 1) + '\n', { flag: 'wx' });
console.log(`${base.voicings.length} existing rows kept, ${rows.length} lesson rows added. Nothing imported.`);
