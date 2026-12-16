// Update the offline highlights in index.html, then run node tests/changelog.cjs --write.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const match=html.match(/const explorerHighlights=([\s\S]*?);\nfunction installHighlights/);
const {features,releases}=JSON.parse(match[1]);
assert(html.includes('What’s new · V'+releases[0][0]+'<'));
assert.equal(new Set(releases.map(row=>row[0])).size,releases.length);
const doc=['# Mechanical Explorer changelog',
 'Major releases and enhancements, newest first. Older releases are grouped by milestone.',
 ...releases.map(([version,title,notes])=>'## V'+version+' • '+title+'\n\n'+notes),
 '# Feature overview',...features.map(([title,notes])=>'## '+title+'\n\n'+notes)].join('\n\n')+'\n';
const file=path.join(root,'CHANGELOG.md');
if(process.argv.includes('--write'))fs.writeFileSync(file,doc);
assert.equal(fs.readFileSync(file,'utf8'),doc,'Run node tests/changelog.cjs --write to synchronize release notes');
console.log('Changelog and offline feature overview match');
