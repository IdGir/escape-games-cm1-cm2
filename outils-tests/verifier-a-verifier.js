#!/usr/bin/env node
'use strict';
/**
 * Contrôle rapide des points ouverts dans les fichiers <jeu>/A-VERIFIER.md.
 * Reprend exactement la règle de outils-docs/etat-production.py :
 * éléments de liste de premier niveau non cochés ([x]), non marqués ✅ et non barrés (~~).
 *
 * Non bloquant (code de sortie 0) : signale en ⚠ les éventuels points restants avant push.
 */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const RACINE = path.resolve(__dirname, '..');
const catPath = path.join(RACINE, 'commun', 'donnees', 'catalogue.js');
const ctx = {};
vm.runInNewContext(fs.readFileSync(catPath, 'utf8'), ctx);
const jeux = (ctx.CATALOGUE && ctx.CATALOGUE.jeux) || [];

let fichiers = 0;
let totalOuverts = 0;
const alertes = [];

for (const jeu of jeux) {
  if (!jeu.dossier) continue;
  const fichier = path.join(RACINE, jeu.dossier, 'A-VERIFIER.md');
  if (!fs.existsSync(fichier)) continue;
  fichiers += 1;
  const lignes = fs.readFileSync(fichier, 'utf8').split(/\r?\n/);
  let ouverts = 0;
  for (const l of lignes) {
    const m = l.match(/^ ?(?:\d+\.|[-*])\s+(.*)/);
    if (!m) continue;
    const texte = m[1].trim();
    if (!texte || /^\[[xX]\]/.test(texte) || texte.includes('✅') || texte.startsWith('~~')) {
      continue;
    }
    ouverts += 1;
  }
  if (ouverts > 0) {
    totalOuverts += ouverts;
    alertes.push({ dossier: jeu.dossier, ouverts });
  }
}

if (totalOuverts === 0) {
  console.log(`✓ A-VERIFIER.md : 0 point ouvert sur ${fichiers} fichier(s).`);
} else {
  console.log(`⚠ A-VERIFIER.md : ${totalOuverts} point(s) ouvert(s) à vérifier (sources officielles) :`);
  for (const a of alertes) {
    console.log(`    ⚠ ${a.dossier}/A-VERIFIER.md : ${a.ouverts} point(s)`);
  }
}
process.exit(0);
