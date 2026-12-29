/** Exemplo opcional. Publicar SO apos configurar SHEET_ID e WEBHOOK_TOKEN em Propriedades do script.
 * Registra apenas metadados; nao copia dados pessoais do comprador.
 * ESTE SCRIPT NAO AUTENTICA A ORIGEM DO PEDIDO DA KIWIFY: CONFIRA NO PAINEL.
 */
function doPost(e) {
  const properties = PropertiesService.getScriptProperties();
  const secret = properties.getProperty('WEBHOOK_TOKEN');
  const sheetId = properties.getProperty('SHEET_ID');
  const supplied = String((e && e.parameter && e.parameter.token) || '');
  if (!secret || secret.length < 24 || !sheetId || supplied !== secret) {
    return ContentService.createTextOutput('token invalido ou configuracao incompleta');
  }
  try {
    if (!e || !e.postData || !e.postData.contents) throw new Error('Sem JSON');
    const data = JSON.parse(e.postData.contents);
    const event = String(data.event || data.event_type || data.type || 'indefinido').slice(0, 100);
    const order = data.order || data.transaction || data.data || {};
    const transactionId = String(data.order_id || data.transaction_id || order.order_id || order.id || data.id || 'sem_identificador').slice(0, 120);
    const sheetDoc = SpreadsheetApp.openById(sheetId);
    const sheet = sheetDoc.getSheetByName('Eventos') || sheetDoc.insertSheet('Eventos');
    const lock = LockService.getScriptLock();
    lock.waitLock(15000);
    try {
      if (sheet.getLastRow() === 0) sheet.appendRow(['Recebido em', 'Evento', 'ID de transacao', 'Validado no painel Kiwify?']);
      const recent = sheet.getLastRow() > 1 ? sheet.getRange(Math.max(2,sheet.getLastRow()-200), 2, Math.min(201,sheet.getLastRow()-1), 2).getValues() : [];
      const dupe = recent.some(row => String(row[0]) === event && String(row[1]) === transactionId && transactionId !== 'sem_identificador');
      if (!dupe) sheet.appendRow([new Date(), event, transactionId, 'NAO - verificar na Kiwify']);
    } finally {lock.releaseLock();}
    return ContentService.createTextOutput('ok');
  } catch (err) {
    console.error(err);
    return ContentService.createTextOutput('erro');
  }
}
