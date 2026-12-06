/* ============================================================
   TABLEAU DE BORD DE L'ENSEIGNANT (enseignant.html)
   ------------------------------------------------------------
   4 onglets simples :
     1. classe    : séance du jour, voyants, QR code et équipes en direct ;
     2. jeux      : grille de tous les jeux + testeur direct d'énigmes ;
     3. resultats : bilan PDF, passeport, résultats, classement, export ;
     4. outils    : préparation, édition/vérification, production, installations, aide.
   ============================================================ */
(function(){
  "use strict";
  const $ = id => document.getElementById(id);
  if(!$("tdb")) return;
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const norm = s => String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const C = window.CATALOGUE || { jeux: [] };
  const S = window.SEANCE || {};
  const SITE = "https://idgir.github.io/escape-games-cm1-cm2/";
  const GITHUB = "https://github.com/IdGir/escape-games-cm1-cm2/blob/escape-games/";
  const etat = { serveur: false, info: null, production: null, installations: null, enLigne: null, maj: null, tab: "classe" };
  window.__tdb = etat;

  async function lireJSON(url, options){
    try{
      const r = await fetch(url, Object.assign({ cache: "no-store" }, options || {}));
      if(!r.ok) return null;
      return await r.json();
    }catch(e){ return null; }
  }
  const titreJeu = id => { const j = (C.jeux || []).find(x => x.id === id || x.dossier === id || (x.immersif || "").split("/").pop() === id); return j ? `${j.icone || ""} ${j.titre}` : id; };
  const dateCourte = iso => { const m = /^(\d{4})-(\d{2})-(\d{2})(?:T(\d{2}):(\d{2}))?/.exec(String(iso || "")); return m ? `${m[3]}/${m[2]}/${m[1]}${m[4] ? " à " + m[4] + " h " + m[5] : ""}` : ""; };
  const texteVersion = v => v && v.numero ? `n° ${v.numero}${v.date ? " du " + dateCourte(v.date).split(" à ")[0] : ""}` : "";

  /* ---------- Navigation par 4 onglets + routage par ancre ---------- */
  const ONGLETS_IDS = ["classe", "jeux", "resultats", "outils"];
  function activerOnglet(nom, sauver){
    if(!ONGLETS_IDS.includes(nom)) nom = "classe";
    etat.tab = nom;
    document.querySelectorAll(".onglets [data-tab]").forEach(b => b.setAttribute("aria-selected", String(b.dataset.tab === nom)));
    ONGLETS_IDS.forEach(id => { const p = $("tab-" + id); if(p) p.hidden = id !== nom; });
    if(sauver !== false){ try{ localStorage.setItem("eg_tdb_tab", nom); }catch(e){} }
  }
  window.__tdbOnglet = activerOnglet;

  document.querySelectorAll(".onglets [data-tab]").forEach(b => {
    b.addEventListener("click", () => activerOnglet(b.dataset.tab));
  });

  function allerAncre(){
    const h = (location.hash || "").slice(1);
    if(!h) return;
    if(ONGLETS_IDS.includes(h)){ activerOnglet(h); return; }
    const cible = $(h);
    if(!cible) return;
    const panneau = cible.closest(".panneau");
    if(panneau && panneau.id && panneau.id.startsWith("tab-")){
      activerOnglet(panneau.id.slice(4), false);
    }
    const det = cible.closest("details");
    if(det) det.open = true;
    if(cible.tagName === "DETAILS") cible.open = true;
    setTimeout(() => { try{ cible.scrollIntoView(); }catch(e){} }, 30);
  }
  window.addEventListener("hashchange", allerAncre);

  /* ---------- Voyants détaillés (pliés si tout vert) ---------- */
  if($("btn-voyants") && $("feu")){
    $("btn-voyants").addEventListener("click", () => {
      const f = $("feu");
      const compact = f.classList.toggle("compact");
      $("btn-voyants").setAttribute("aria-expanded", String(!compact));
      $("btn-voyants").textContent = compact ? "Voir l'état détaillé" : "Masquer les détails OK";
    });
  }

  /* ---------- Mode projection ---------- */
  function projection(actif){
    document.body.classList.toggle("projection", actif);
    if(actif) activerOnglet("classe", false);
    $("btn-projection").setAttribute("aria-pressed", String(actif));
    $("btn-projection").textContent = actif ? "📽️ Quitter la projection" : "📽️ Mode projection";
    try{ localStorage.setItem("eg_tdb_projection", actif ? "1" : ""); }catch(e){}
  }
  $("btn-projection").addEventListener("click", () => projection(!document.body.classList.contains("projection")));
  try{ if(localStorage.getItem("eg_tdb_projection") === "1") projection(true); }catch(e){}

  /* ---------- Barre d'état : un bouton pour chaque voyant orange ou rouge ---------- */
  const BOUTONS = {
    version: () => `<button type="button" class="mini" data-action="maj">🔄 Mettre à jour cette installation</button>`,
    medias: () => `<a class="mini" href="verifier.html">🔍 Voir les médias</a>`,
    resultats: () => `<a class="mini" href="#aide-resultats">❓ Comment faire</a>`,
    sauvegarde: () => `<a class="mini" href="#aide-sauvegarde">❓ Comment faire</a>`,
    serveur: () => `<a class="mini" href="#aide-serveur">❓ Lancer le serveur</a>`
  };
  function boutonsFeu(){
    document.querySelectorAll("#feu .voyant.orange, #feu .voyant.rouge").forEach(v => {
      if(v.querySelector(".mini")) return;
      const nom = v.textContent.trim();
      const id = v.dataset.id || (/^Serveur/.test(nom) ? "serveur" : /^Version/.test(nom) ? "version" : /^Médias/.test(nom) ? "medias" :
        /^Dossier des résultats/.test(nom) ? "resultats" : /^Sauvegarde/.test(nom) ? "sauvegarde" : "");
      if(BOUTONS[id]) v.querySelector("span:last-child").insertAdjacentHTML("beforeend", BOUTONS[id]());
    });
  }
  if(window.MutationObserver && $("feu")) new MutationObserver(boutonsFeu).observe($("feu"), { childList: true });
  if($("feu")){
    $("feu").addEventListener("click", e => {
      if(e.target.closest("[data-action=maj]")){ activerOnglet("outils"); $("installations").scrollIntoView(); lancerMaj(); }
      const a = e.target.closest("a[href^='#']");
      if(a){ setTimeout(allerAncre, 10); }
    });
  }

  /* ---------- En direct : QR code et équipes ---------- */
  function dessinerQR(texte){
    if(typeof window.qrcode !== "function") return;
    const qr = window.qrcode(0, "M"); qr.addData(texte); qr.make();
    const n = qr.getModuleCount(), m = 2;
    let d = "";
    for(let y = 0; y < n; y++) for(let x = 0; x < n; x++) if(qr.isDark(y, x)) d += `M${x + m},${y + m}h1v1h-1z`;
    $("qr-eleves").innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${n + 2 * m} ${n + 2 * m}" shape-rendering="crispEdges" role="img" aria-label="QR code de l'adresse des élèves"><rect width="100%" height="100%" fill="#fff"/><path d="${d}" fill="#000"/></svg>`;
  }
  const duree = ms => { if(!ms && ms !== 0) return "—"; const s = Math.round(ms / 1000); return `${Math.floor(s / 60)} min ${String(s % 60).padStart(2, "0")}`; };
  function afficherEquipes(liste){
    const z = $("equipes");
    if(!liste.length){ z.innerHTML = `<p class="vide-direct">Aucune équipe connectée pour l'instant. Les équipes apparaissent dès qu'elles jouent depuis l'adresse ci-contre.</p>`; return; }
    liste.sort((a, b) => String(a.jeu).localeCompare(String(b.jeu)) || (b.enigmesReussies || 0) - (a.enigmesReussies || 0) || (b.score || 0) - (a.score || 0));
    z.innerHTML = `<table><thead><tr><th>Équipe</th><th>Jeu</th><th>Progression</th><th>Énigme en cours</th><th>Temps</th><th>Aides</th><th>État</th></tr></thead><tbody>` +
      liste.map(e => {
        const reussies = e.enigmesReussies != null ? e.enigmesReussies : (e.fragments || []).length;
        const aides = (e.indicesTotal || 0) + (e.pouces || 0) + (e.passees || 0);
        const et = e.fini ? `<span class="badge fini">🏁 fini</span>` : e.enPause ? `<span class="badge pause">⏸️ pause</span>` : `<span class="badge jeu">▶ en jeu</span>`;
        return `<tr><td><b>${esc(e.equipe)}</b>${e.niveau ? `<small>${esc(e.niveau)}</small>` : ""}</td><td>${esc(titreJeu(e.jeu))}</td>` +
          `<td>${e.salle != null ? "étape " + esc(e.salle) + " · " : ""}${esc(reussies)} énigme${reussies > 1 ? "s" : ""} réussie${reussies > 1 ? "s" : ""}${e.score != null ? " · " + esc(e.score) + " pts" : ""}</td>` +
          `<td>${e.enigme ? esc(e.enigme) : "—"}</td><td>${duree(e.msEcoules)}</td>` +
          `<td>${aides ? `${esc(e.indicesTotal || 0)} indice(s)${e.pouces ? " · " + esc(e.pouces) + " coup(s) de pouce" : ""}${e.passees ? " · " + esc(e.passees) + " passée(s)" : ""}` : "aucune"}</td><td>${et}</td></tr>`;
      }).join("") + `</tbody></table>`;
  }
  let minuteur = null;
  async function suivre(){
    const r = await lireJSON("/api/equipes");
    if(r && Array.isArray(r.equipes)){ afficherEquipes(r.equipes); etat.equipes = r.equipes.length; majChromebooks(); }
    clearTimeout(minuteur);
    minuteur = setTimeout(suivre, 5000);
  }

  /* ---------- Onglet 2 : Catalogue complet & Testeur d'énigmes ---------- */
  const EXTRAS_CATALOGUE = [
    { id: "vingt-mille-lieues", dossier: "vingt-mille-lieues", titre: "Le Journal du Nautilus", matiere: "Modèle immersif", icone: "🔱", couleurs: ["#1b3b5a", "#c9a227"],
      resume: "Modèle de référence du moteur immersif : 5 escales sous-marines avec le capitaine Nemo." }
  ];
  function jeuxCatalogue(){
    const liste = (C.jeux || []).filter(j => j.dossier || j.immersif);
    const ids = new Set(liste.map(j => j.id || j.dossier));
    return liste.concat(EXTRAS_CATALOGUE.filter(e => !ids.has(e.id)));
  }

  let filtreCat = "tous";
  function afficherCatalogue(){
    const grille = $("grille-jeux");
    if(!grille) return;
    const q = norm($("filtre-catalogue") ? $("filtre-catalogue").value.trim() : "");
    const pNow = S.periodeDe ? S.periodeDe(new Date()) : "";
    const aNow = S.anneeDe ? S.anneeDe(new Date()) : "";
    const tous = jeuxCatalogue();
    const gardes = tous.filter(j => {
      if(filtreCat === "periode"){
        if(!((j.periodes || []).includes(pNow) && String(j.annee || "").includes(aNow))) return false;
      }else if(filtreCat === "anneeA"){
        if(!String(j.annee || "").includes("A")) return false;
      }else if(filtreCat === "anneeB"){
        if(!String(j.annee || "").includes("B")) return false;
      }else if(filtreCat !== "tous"){
        if(j.matiere !== filtreCat) return false;
      }
      if(!q) return true;
      return norm([j.titre, j.matiere, j.resume, j.competences, (j.periodes || []).join(" ")].join(" ")).includes(q);
    });

    if($("compte-catalogue")) $("compte-catalogue").textContent = `${gardes.length} jeu${gardes.length > 1 ? "x" : ""} sur ${tous.length}`;
    if(!gardes.length){
      grille.innerHTML = `<p class="vide-direct">Aucun escape game ne correspond à cette recherche.</p>`;
      return;
    }

    const prodMap = new Map(((etat.production && etat.production.jeux) || []).map(p => [p.id, p]));
    grille.innerHTML = gardes.map(j => {
      const id = j.dossier || j.id;
      const couleur = (j.couleurs && j.couleurs[0]) || "#1d3a8a";
      const urlJouer = (j.immersif || j.dossier) + "/";
      const aClassique = j.immersif && j.dossier && j.classique !== false;
      const urlProf = j.immersif ? j.immersif + "/prof.html" : (j.dossier && j.dossier !== "mission-geo" ? j.dossier + "/prof.html" : "");
      const prod = prodMap.get(id);
      const per = j.periodes && j.periodes.length ? `${j.periodes.join("-")} · Année ${j.annee || ""}` : (j.libre ? "Révision libre" : "");
      return `<article class="carte-jeu" style="--c:${esc(couleur)}">
        <div class="carte-jeu-entete">
          <h3>${esc(j.icone || "🎮")} ${esc(j.titre)}</h3>
        </div>
        <div class="meta-jeu">
          <span class="pill">${esc(j.matiere || "Jeu")}</span>
          ${per ? `<span class="pill periode">${esc(per)}</span>` : ""}
          ${j.medias_en_attente ? `<span class="pill alerte">Médias en cours</span>` : ""}
          ${prod && prod.sensible ? `<span class="pill alerte">À relire</span>` : ""}
        </div>
        <p class="resume">${esc(j.resume || j.competences || "")}</p>
        <div class="actions-principales">
          <a class="btn-jeu jouer" href="${esc(urlJouer)}" target="_blank" rel="noopener">▶ Jouer</a>
          <button type="button" class="btn-jeu tester" data-tester-jeu="${esc(id)}">🧩 Tester les énigmes</button>
        </div>
        <div class="actions-secondaires">
          <button type="button" data-seance-jeu="${esc(id)}">🎯 Mettre en séance</button>
          <a href="pack-impression.html?jeu=${encodeURIComponent(id)}" target="_blank" rel="noopener">🖨️ Pack</a>
          ${prod && prod.lecons ? `<a href="${esc(prod.lecons)}" target="_blank" rel="noopener">📄 Leçons A4</a>` : ""}
          ${aClassique ? `<a href="${esc(j.dossier)}/" target="_blank" rel="noopener">🎓 Classique</a>` : ""}
          ${etat.serveur && urlProf ? `<a href="${esc(urlProf)}" target="_blank" rel="noopener">🎛️ Piloter</a>` : ""}
          <a href="${GITHUB}${esc(j.dossier || id)}/GUIDE-PEDAGOGIQUE.md" target="_blank" rel="noopener">📘 Guide</a>
          <a href="${GITHUB}${esc(j.dossier || id)}/README.md" target="_blank" rel="noopener">🔑 Solutions</a>
        </div>
      </article>`;
    }).join("");
  }

  if($("filtre-catalogue")) $("filtre-catalogue").addEventListener("input", afficherCatalogue);
  if($("filtres-catalogue")){
    $("filtres-catalogue").addEventListener("click", e => {
      const b = e.target.closest("button[data-cat]"); if(!b) return;
      filtreCat = b.dataset.cat;
      document.querySelectorAll("#filtres-catalogue button").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
      afficherCatalogue();
    });
  }
  if($("grille-jeux")){
    $("grille-jeux").addEventListener("click", e => {
      const t = e.target.closest("[data-tester-jeu]");
      if(t){ ouvrirTesteurEnigmes(t.dataset.testerJeu); return; }
      const s = e.target.closest("[data-seance-jeu]");
      if(s && typeof window.__portailChoisir === "function"){
        window.__portailChoisir(s.dataset.seanceJeu, "");
        activerOnglet("classe");
        $("seance").scrollIntoView();
      }
    });
  }

  /* ---------- Modale : Testeur d'énigmes (tous les jeux) ---------- */
  function ouvrirDialog(dlg){
    if(typeof dlg.showModal === "function"){ try{ dlg.showModal(); return; }catch(e){} }
    dlg.setAttribute("open", "");
  }
  function fermerDialog(dlg){
    if(typeof dlg.close === "function" && dlg.open){ try{ dlg.close(); return; }catch(e){} }
    dlg.removeAttribute("open");
  }

  async function ouvrirTesteurEnigmes(id, gradeInitial){
    const dlg = $("modale-enigmes"), corps = $("modale-enigmes-corps"), titreEl = $("modale-enigmes-titre");
    if(!dlg || !corps) return;
    const j = jeuxCatalogue().find(x => (x.dossier || x.id) === id || x.id === id);
    if(!j) return;

    titreEl.textContent = `🧩 Tester les énigmes — ${j.icone || ""} ${j.titre}`;
    corps.innerHTML = `<p class="modale-info">Chargement des énigmes…</p>`;
    ouvrirDialog(dlg);

    const baseImmersif = j.immersif ? j.immersif + "/" : (id === "vingt-mille-lieues" ? "vingt-mille-lieues/" : "");
    const baseClassique = j.dossier ? j.dossier + "/" : "";

    if(baseImmersif){
      const data = await lireJSON(baseImmersif + "assets/data/enigmes.json");
      if(data && Array.isArray(data.escales)){
        const niveaux = data.niveaux || [];
        let niveau = gradeInitial && niveaux.some(n => n.id === gradeInitial)
          ? gradeInitial : (niveaux.find(n => n.id === "matelot") || niveaux[0] || { id: "matelot" }).id;

        const rendreImmersif = () => {
          const btnsNiv = niveaux.map(n => `<button type="button" data-niv="${esc(n.id)}" aria-pressed="${n.id === niveau}">${esc(n.icone || "")} ${esc(n.nom)} (${esc(n.equivalent || "")})</button>`).join("");
          const blocs = data.escales.map(es => {
            const liens = (es.enigmes || []).map((en, idx) =>
              `<a class="btn-enigme" href="${esc(baseImmersif)}?verif=1&escale=${encodeURIComponent(es.numero)}&niveau=${encodeURIComponent(niveau)}&enigme=${idx + 1}" target="_blank" rel="noopener">` +
              `▶ ${idx + 1}. ${esc(en.titre || en.id)} <small>(${esc(en.type || "énigme")})</small></a>`
            ).join("");
            return `<div class="escale-bloc"><h3>Étape ${esc(es.numero)} — ${esc(es.titre || "")}</h3><div class="liste-enigmes">${liens}</div></div>`;
          }).join("");
          corps.innerHTML = `<p class="modale-info">Chaque bouton ouvre directement l'énigme dans un nouvel onglet, <b>sans rien enregistrer</b> (la partie des élèves reste intacte).</p>` +
            `<div class="modale-niveaux" role="group" aria-label="Grade à tester">${btnsNiv}</div>${blocs}` +
            `<div class="modale-pied">` +
            `<a class="btn-enigme" href="${esc(baseImmersif)}?verif=1&coffre=1&niveau=${encodeURIComponent(niveau)}" target="_blank" rel="noopener">🏁 Tester le coffre final</a>` +
            `<a class="btn-enigme" href="verifier.html#${encodeURIComponent(id)}" target="_blank" rel="noopener">🔍 Médias et fichiers de ce jeu</a>` +
            `</div>`;
        };
        corps.onclick = e => {
          const b = e.target.closest("button[data-niv]");
          if(b){ niveau = b.dataset.niv; rendreImmersif(); }
        };
        rendreImmersif();
        return;
      }
    }

    // Repli pour les jeux classiques sans moteur immersif (Déclaration, Tour du monde)
    if(baseClassique){
      const dial = await lireJSON(baseClassique + "assets/data/dialogues.json");
      if(dial && Array.isArray(dial.salles)){
        let niv = "CM1";
        const rendreClassique = () => {
          const btns = ["CM1", "CM2"].map(n => `<button type="button" data-niv="${n}" aria-pressed="${n === niv}">${n}</button>`).join("");
          const liens = dial.salles.map(s =>
            `<a class="btn-enigme" href="${esc(baseClassique)}?salle=${encodeURIComponent(s.num)}&niveau=${niv}" target="_blank" rel="noopener">▶ Salle ${esc(s.num)} — ${esc(s.titre)}</a>`
          ).join("");
          corps.innerHTML = `<p class="modale-info">Ouvre directement la salle choisie dans un nouvel onglet.</p>` +
            `<div class="modale-niveaux">${btns}</div>` +
            `<div class="escale-bloc"><h3>Salles du jeu</h3><div class="liste-enigmes">${liens}</div></div>` +
            `<div class="modale-pied">` +
            `<a class="btn-enigme" href="${esc(baseClassique)}?salle=6&niveau=${niv}" target="_blank" rel="noopener">🏁 Tester la fin et le quizz</a>` +
            `<a class="btn-enigme" href="verifier.html#${encodeURIComponent(id)}" target="_blank" rel="noopener">🔍 Médias et fichiers de ce jeu</a>` +
            `</div>`;
        };
        corps.onclick = e => {
          const b = e.target.closest("button[data-niv]");
          if(b){ niv = b.dataset.niv; rendreClassique(); }
        };
        rendreClassique();
        return;
      }
    }

    corps.innerHTML = `<p class="modale-info">Impossible de charger les énigmes ici (ouvrez cette page via <code>Escape-Games.exe</code> ou <code>lancer.bat</code>). <a href="${esc(baseImmersif || baseClassique)}" target="_blank" rel="noopener">Ouvrir le jeu</a></p>`;
  }
  window.ouvrirTesteurEnigmes = ouvrirTesteurEnigmes;
  if($("modale-enigmes-fermer") && $("modale-enigmes")){
    $("modale-enigmes-fermer").addEventListener("click", () => fermerDialog($("modale-enigmes")));
    $("modale-enigmes").addEventListener("click", e => { if(e.target === $("modale-enigmes")) fermerDialog($("modale-enigmes")); });
  }

  /* ---------- Après la séance ---------- */
  function liensApres(){
    const p = window.__portail || {};
    const jeu = (p.seance && p.seance.jeu) || p.jeu || "";
    if(jeu && $("lien-bilan")) $("lien-bilan").href = "resultats.html?fin=" + encodeURIComponent(jeu);
    if($("lien-export")){
      $("lien-export").hidden = !etat.serveur;
      if(etat.serveur) $("lien-export").href = "/api/export";
    }
  }

  /* ---------- Production et qualité ---------- */
  let filtre = "tous";
  const oui = (v, texte) => v ? `<span class="ok">✔${texte ? " " + texte : ""}</span>` : `<span class="non">✗</span>`;
  function afficherProduction(){
    const P = etat.production;
    if(!P || !P.jeux){ $("production-source").textContent = "État de production indisponible."; return; }
    const t = P.totaux || {};
    $("production-source").innerHTML = P.direct ? `🟢 Calculé à l'instant sur ce PC.` : `Photographie du ${esc(dateCourte(P.genere))} (sans serveur local). Pour l'état exact : ouvrez ce tableau de bord sur le PC principal.`;
    $("production-compteurs").innerHTML = [
      ["fini", t.finis, "jeu(x) fini(s)"], ["en-cours", t.en_cours, "en cours"], ["sensible", t.sensibles, "sensible(s) à relire"],
      ["medias", (t.images || 0) + (t.videos || 0), `médias manquants (${t.images || 0} images, ${t.videos || 0} vidéos)`],
      ["voix", t.sans_voix, "jeu(x) sans voix"], ["verifier", t.a_verifier, "points « À vérifier » ouverts"], ["credit", t.sans_credit, "médias sans crédit"]
    ].map(([c, n, l]) => `<div class="compteur ${c}"><b>${esc(n == null ? "—" : n)}</b><span>${esc(l)}</span></div>`).join("");
    const garder = j => filtre === "tous" || (filtre === "fini" && j.etat === "fini") || (filtre === "en-cours" && j.etat !== "fini") ||
      (filtre === "sensible" && j.sensible) || (filtre === "medias" && j.medias && (j.medias.images || j.medias.videos));
    const lignes = P.jeux.filter(garder).map(j => {
      const m = j.medias;
      const badge = j.etat === "fini" ? `<span class="badge fini">✅ Fini</span>` : `<span class="badge cours">🛠️ En cours</span>`;
      return `<tr data-jeu="${esc(j.id)}"><td class="jeu">${esc(j.icone)} <b>${esc(j.titre)}</b><small>${j.num ? "n° " + esc(j.num) + " · " : ""}${esc(j.matiere)}${j.annee ? " · année " + esc(j.annee) : ""}</small></td>` +
        `<td>${badge}${j.sensible ? `<span class="badge sensible" title="${esc(j.sensible)}">⚠️ À relire</span>` : ""}</td>` +
        `<td>${m ? (m.images || m.videos ? `<span class="non">${m.images ? esc(m.images) + " image(s)" : ""}${m.images && m.videos ? ", " : ""}${m.videos ? esc(m.videos) + " vidéo(s)" : ""}</span>` : oui(true, m.attendus + "/" + m.attendus)) : "—"}</td>` +
        `<td>${j.immersif ? (j.voix ? `<span class="ok">✔ ${esc(j.voix)}</span>` : `<span class="non">✗ aucune</span>`) : "—"}</td>` +
        `<td>${j.lecons ? `<a href="${esc(j.lecons)}">✔ A4</a>` : oui(false)}</td><td>${j.evaluations && /\.html$/.test(j.evaluations) ? `<a href="${esc(j.evaluations)}">✔ Évaluations</a>` : oui(!!j.evaluations)}</td>` +
        `<td>${oui(!!j.affiche, "affiche")} ${oui(!!j.bande_annonce, "bande-annonce")}</td>` +
        `<td>${j.a_verifier == null ? "—" : j.a_verifier ? `<span class="non">${esc(j.a_verifier)}</span>` : oui(true)}</td>` +
        `<td>${j.sans_credit ? `<span class="non">${esc(j.sans_credit)}</span>` : oui(true)}</td>` +
        `<td class="manque">${j.manque && j.manque.length ? esc(j.manque.join(" · ")) : "rien"}</td></tr>`;
    });
    $("production-table").querySelector("tbody").innerHTML = lignes.join("") || `<tr><td colspan="10" class="vide">Aucun jeu dans ce filtre.</td></tr>`;
    $("a-relire").innerHTML = (P.a_relire || []).map(x => `<li class="${x.priorite === 1 ? "prio" : ""}"><b>${esc(x.titre)}</b> — ${esc(x.point)}</li>`).join("") || "<li>Rien à relire.</li>";
  }
  $("production-filtres").addEventListener("click", e => {
    const b = e.target.closest("button[data-filtre]"); if(!b) return;
    filtre = b.dataset.filtre;
    document.querySelectorAll("#production-filtres button").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
    afficherProduction();
  });

  /* ---------- Installations ---------- */
  const NOMS_ROLES = { principal: "PC principal", ecole: "PC de l'école", nextcloud: "Copie Nextcloud", archive: "Copie installée par archive", copie: "Copie des jeux" };
  function ligneInstallation(nom, v, ref, action, ici){
    let etatTxt = `<span class="badge inconnu">inconnue</span>`;
    if(v && v.numero && ref){
      const ecart = ref - v.numero;
      etatTxt = ecart <= 0 ? `<span class="badge fini">✅ à jour</span>` : `<span class="badge retard">⏳ ${esc(ecart)} version${ecart > 1 ? "s" : ""} de retard</span>`;
    }else if(v && v.numero){ etatTxt = `<span class="badge fini">—</span>`; }
    return `<tr${ici ? ' class="ici"' : ""}><td><b>${esc(nom)}</b>${ici ? ` <span class="badge ici">vous êtes ici</span>` : ""}</td><td>${v && v.numero ? esc(texteVersion(v)) : "—"}</td>` +
      `<td>${v && (v.vu || v.copie_du) ? esc(dateCourte(v.vu || v.copie_du)) : v && v.date ? esc(dateCourte(v.date)) : "—"}</td><td>${etatTxt}</td><td class="action">${action}</td></tr>`;
  }
  function majChromebooks(){ const c = $("ligne-chromebooks"); if(c && etat.equipes != null) c.textContent = `${etat.equipes} équipe(s) connectée(s) en ce moment.`; }
  function afficherInstallations(){
    const I = etat.installations, enLigne = (I && I.en_ligne) || etat.enLigne;
    const ici = I && I.ici;
    const fiches = (I && I.fiches) || [];
    const ecole = (ici && ici.ecole) ? ici : fiches.find(f => f.ecole);
    const nc = I && I.nextcloud;
    const ncV = ici && ici.role === "nextcloud" ? ici : nc && nc.existe ? Object.assign({}, nc.version, { copie_du: nc.copie_du }) : null;
    const principal = ici && ici.role === "principal" ? ici : fiches.find(f => f.role === "principal");
    const ref = Math.max(0, ...[principal, ecole, ncV, enLigne].filter(Boolean).map(v => +v.numero || 0)) || 0;
    const r = [];
    r.push(ligneInstallation("PC principal (E:\\IDRISS\\PROJET ESCAPE GAMES)", principal, ref,
      principal ? "Source des jeux : rien à mettre à jour ici." : "Ouvrez ce tableau de bord sur le PC principal (Escape-Games.exe).", ici && ici.role === "principal"));
    r.push(ligneInstallation("PC de l'école", ecole, ref,
      ecole ? "Fermer puis rouvrir la session Windows, ou double-clic sur <code>demarrer-ecole.bat</code>." : "Inconnu ici : sur le PC de l'école, ouvrez ce tableau de bord, ou lancez <code>diagnostic.bat</code>.", !!(ici && ici.ecole)));
    r.push(ligneInstallation("Copie Nextcloud", ncV, ref,
      nc && !nc.existe ? `Dossier introuvable (${esc(nc.dossier)}) : écrivez le bon chemin dans <code>outils-ecole\\dossier-nextcloud.txt</code>.` :
      "Sur le PC principal : bouton « Mettre à jour cette installation », ou double-clic sur <code>mettre-a-jour-nextcloud.bat</code>.", !!(ici && ici.role === "nextcloud")));
    r.push(ligneInstallation("Site en ligne (GitHub Pages)", enLigne, ref,
      `Publier depuis le PC principal (après relecture des jeux sensibles) : <code>git push origin escape-games</code>. <a href="#aide-publier">Pas à pas</a>`, !I && /github\.io$/.test(location.hostname)));
    r.push(`<tr><td><b>Chromebooks des élèves</b></td><td colspan="3">Même version que le PC (ou le site) d'où ils jouent. Application installée : mise à jour à la connexion suivante.</td><td class="action" id="ligne-chromebooks">${etat.serveur ? "" : "Rien à faire."}</td></tr>`);
    $("installations-table").querySelector("tbody").innerHTML = r.join("");
    $("installations-ici").innerHTML = ici ? `Vous êtes sur <b>${esc(NOMS_ROLES[ici.role] || ici.role)}</b> (${esc(ici.machine)}), version <b>${esc(ici.texte || "inconnue")}</b>${ici.commit ? " · commit " + esc(ici.commit.slice(0, 7)) : ""}.`
      : `Serveur local absent : seule la version du site en ligne est connue${enLigne ? " (" + esc(texteVersion(enLigne)) + ")" : ""}. Le bouton de mise à jour marche quand la page est ouverte par <code>Escape-Games.exe</code> ou <code>lancer.bat</code>.`;
    $("btn-maj").disabled = !I;
    majChromebooks();
  }
  async function lancerMaj(){
    if(!etat.serveur){ $("maj-journal").hidden = false; $("maj-journal").textContent = "Le serveur local n'est pas lancé : double-clic sur Escape-Games.exe (ou lancer.bat), puis rouvrez cette page."; return; }
    const b = $("btn-maj"); b.disabled = true; b.textContent = "⏳ Mise à jour en cours…";
    $("maj-journal").hidden = false; $("maj-journal").textContent = "Démarrage…";
    let r = await lireJSON("/api/mettre-a-jour", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
    for(let i = 0; r && r.en_cours && i < 2400; i++){
      $("maj-journal").textContent = (r.lignes || []).join("\n") || "…";
      await new Promise(f => setTimeout(f, window.__tdbPas || 1500));
      r = await lireJSON("/api/mettre-a-jour");
    }
    $("maj-journal").textContent = r ? ((r.lignes || []).join("\n") + (r.ok ? "\n✅ Terminé." : "\n⚠️ Terminé avec un problème : lisez les lignes ci-dessus.")) : "Pas de réponse du serveur Escape Games (relancez Escape-Games.exe).";
    b.disabled = false; b.textContent = "🔄 Mettre à jour cette installation";
    etat.maj = r;
    if(r) chargerInstallations();
  }
  $("btn-maj").addEventListener("click", lancerMaj);
  async function chargerInstallations(){
    etat.installations = etat.serveur ? await lireJSON("/api/installations") : null;
    if(!(etat.installations && etat.installations.en_ligne))
      etat.enLigne = await lireJSON((/github\.io$/.test(location.hostname) ? "" : SITE) + "version.json?t=" + Date.now());
    afficherInstallations();
  }

  /* ---------- Démarrage ---------- */
  (async function(){
    if(location.hash) allerAncre();
    else{
      try{ const t = localStorage.getItem("eg_tdb_tab"); if(t && ONGLETS_IDS.includes(t)) activerOnglet(t, false); }catch(e){}
    }
    etat.info = await lireJSON("/api/info");
    etat.serveur = !!(etat.info && etat.info.ip);
    if(etat.serveur){
      const adresse = `http://${etat.info.ip}${+etat.info.port === 80 ? "" : ":" + etat.info.port}/`;
      $("adresse-eleves").innerHTML = `Adresse des élèves : <b>${esc(adresse)}</b>`;
      dessinerQR(adresse);
      $("direct-etat").textContent = "Mise à jour toutes les 5 secondes.";
      suivre();
    }else{
      $("adresse-eleves").innerHTML = `Sans serveur local, les élèves jouent sur le site en ligne : <b>${esc(SITE)}</b>`;
      dessinerQR(SITE);
      $("direct-etat").innerHTML = `Le suivi en direct marche avec le serveur local : double-clic sur <code>Escape-Games.exe</code> (ou <code>lancer.bat</code>) sur le PC de la classe. <a href="#aide-serveur">Pas à pas</a>`;
      $("equipes").innerHTML = "";
    }
    const p = etat.serveur ? await lireJSON("/api/production") : null;
    etat.production = p && p.jeux ? p : window.PRODUCTION || null;
    afficherCatalogue();
    afficherProduction();
    await chargerInstallations();
    liensApres();
    setTimeout(liensApres, 1500);
    boutonsFeu();
    window.__tdbPret = true;
  })();
})();
