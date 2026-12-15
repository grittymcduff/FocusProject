// Guard against version skew between the served app and its offline shell.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const read = name => fs.readFileSync(path.join(__dirname, '..', name), 'utf8');
const app = read('index.html');
const version = read('README.md').split('\n')[0].match(/v\d+\.\d+$/)[0];
assert(read('sw.js').includes("CACHE='focus-explorer-" + version + "'"));
assert(app.includes("vehicleLabel()+' • " + version + "'"));
assert(app.includes('id="activeVehicle">' + version + ' •'));
assert(!/<script[^>]+src=/i.test(app));
console.log(version, 'release shell matches the offline cache');
