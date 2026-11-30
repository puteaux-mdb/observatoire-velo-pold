/**
 * Carte des carrefours dangereux – backend Google Sheets (version 2).
 *
 * Installation : coller ce code dans Extensions → Apps Script DEPUIS LA FEUILLE,
 * puis Déployer → Gérer les déploiements → Modifier → Version : Nouvelle version.
 *
 * Si le script a été créé depuis script.google.com (et non depuis la feuille),
 * coller l'ID de la feuille ci-dessous (la partie entre /d/ et /edit de son adresse).
 *
 * Test : ouvrir  …/exec?debug=1  → indique la feuille utilisée.
 *
 * Colonnes de l'onglet "Signalements" :
 * date | lat | lng | type | tags | commentaire | profil | visible
 * -> Mettre "non" dans "visible" pour masquer un point (modération).
 */
const SHEET_ID = ""; // facultatif
const SHEET = "Signalements";
const BOUNDS = { latMin: 48.85, latMax: 48.93, lngMin: 2.18, lngMax: 2.30 };
const TYPES = ["danger", "gene", "bien"];

function getSpreadsheet_() {
  if (SHEET_ID) return SpreadsheetApp.openById(SHEET_ID);
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  if (!ss) throw new Error("Aucune feuille liée : renseigner SHEET_ID en haut du script.");
  return ss;
}

function getSheet_() {
  const ss = getSpreadsheet_();
  let sh = ss.getSheetByName(SHEET);
  if (!sh) {
    sh = ss.insertSheet(SHEET);
    sh.appendRow(["date", "lat", "lng", "type", "tags", "commentaire", "profil", "visible"]);
    sh.setFrozenRows(1);
  }
  return sh;
}

function addPoint_(p) {
  const lat = Number(p.lat), lng = Number(p.lng);
  if (!(lat > BOUNDS.latMin && lat < BOUNDS.latMax && lng > BOUNDS.lngMin && lng < BOUNDS.lngMax)) {
    return { ok: false, error: "hors zone" };
  }
  if (TYPES.indexOf(p.type) < 0) return { ok: false, error: "type inconnu" };
  const clean = s => String(s || "").replace(/^[=+\-@]/, "'").slice(0, 500); // anti-injection de formules
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    getSheet_().appendRow([new Date(), lat, lng, p.type, clean(p.tags), clean(p.comment), clean(p.profil), "oui"]);
  } finally {
    lock.releaseLock();
  }
  return { ok: true };
}

function listPoints_() {
  return getSheet_().getDataRange().getValues().slice(1)
    .filter(r => String(r[7]).toLowerCase() !== "non")
    .map(r => ({ lat: r[1], lng: r[2], type: r[3], tags: r[4], comment: r[5] }));
}

function doGet(e) {
  const q = (e && e.parameter) || {};
  try {
    if (q.debug) {
      const ss = getSpreadsheet_();
      const sh = getSheet_();
      return out_({ ok: true, version: 2, feuille: ss.getName(), url: ss.getUrl(), signalements: sh.getLastRow() - 1 });
    }
    if (q.action === "add") return out_(addPoint_(JSON.parse(q.d || "{}")));
    return out_(listPoints_());
  } catch (err) {
    return out_({ ok: false, error: String(err) });
  }
}

// Conservé pour compatibilité avec l'ancienne version de la page
function doPost(e) {
  try {
    return out_(addPoint_(JSON.parse(e.postData.contents)));
  } catch (err) {
    return out_({ ok: false, error: String(err) });
  }
}

function out_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
