/**
 * Backend gratuit : une feuille Google Sheets + ce script.
 * Installation : voir README.md (5 minutes).
 *
 * Colonnes de la feuille "Signalements" :
 * date | lat | lng | type | tags | commentaire | profil | visible
 * -> Mettez "non" dans la colonne "visible" pour masquer un point (modération).
 */
const SHEET = "Signalements";
const BOUNDS = { latMin: 48.85, latMax: 48.93, lngMin: 2.18, lngMax: 2.30 };
const TYPES = ["danger", "gene", "bien"];

function getSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET);
  if (!sh) {
    sh = ss.insertSheet(SHEET);
    sh.appendRow(["date", "lat", "lng", "type", "tags", "commentaire", "profil", "visible"]);
    sh.setFrozenRows(1);
  }
  return sh;
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const p = JSON.parse(e.postData.contents);
    const lat = Number(p.lat), lng = Number(p.lng);
    if (!(lat > BOUNDS.latMin && lat < BOUNDS.latMax && lng > BOUNDS.lngMin && lng < BOUNDS.lngMax)) return out_({ ok: false });
    if (TYPES.indexOf(p.type) < 0) return out_({ ok: false });
    const clean = s => String(s || "").replace(/^[=+\-@]/, "'").slice(0, 500); // anti-injection de formules
    getSheet_().appendRow([new Date(), lat, lng, p.type, clean(p.tags), clean(p.comment), clean(p.profil), "oui"]);
    return out_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  const rows = getSheet_().getDataRange().getValues().slice(1);
  const data = rows
    .filter(r => String(r[7]).toLowerCase() !== "non")
    .map(r => ({ lat: r[1], lng: r[2], type: r[3], tags: r[4], comment: r[5] }));
  return out_(data);
}

function out_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
