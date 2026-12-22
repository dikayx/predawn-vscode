// Generates themes/*.json from src/palette.json and src/*.template.json.
import { readFileSync, writeFileSync } from 'node:fs';

const read = (path) => readFileSync(new URL(`../${path}`, import.meta.url), 'utf8');
const palette = JSON.parse(read('src/palette.json'));

for (const kind of ['dark', 'light']) {
  const output = read(`src/${kind}.template.json`).replace(/\{([a-zA-Z.]+)\}/g, (_, key) => {
    const value = key.split('.').reduce((node, part) => node?.[part], palette[kind]);
    if (!value) throw new Error(`Unknown color "${key}" in ${kind} template`);
    return value;
  });
  JSON.parse(output);
  writeFileSync(new URL(`../themes/predawn-${kind}-color-theme.json`, import.meta.url), `${output.trimEnd()}\n`);
}
