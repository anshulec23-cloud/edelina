// Reads the maths straight out of a lesson page, so the tests check the code that readers run.
import fs from 'node:fs';
import {spawnSync} from 'node:child_process';
export const html = name => fs.readFileSync(new URL(`../${name}.html`, import.meta.url), 'utf8');
export const model = name => new Function(html(name).match(/<script id="model">([\s\S]*?)<\/script>/)[1] + ';return M')();
export const code = (name, id) => html(name).match(new RegExp(`<code id="${id}">([\\s\\S]*?)</code>`))[1].replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
export const has = (cmd, arg) => spawnSync(cmd, [arg]).error === undefined;
// The answer marked as right for step n.
export const answer = (name, n) => { const g = html(name).match(new RegExp(`<section[^>]*id="s${n}"[\\s\\S]*?data-right="(\\d)"[\\s\\S]*?</div>`)); return [...g[0].matchAll(/<button>(.*?)<\/button>/g)][+g[1]][1]; };
export const near = (a, b, rel) => Math.abs(a - b) <= rel * Math.abs(b);
