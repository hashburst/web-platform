# HashBurst Node Installer v2.2.3

[GitHub](https://github.com/hashburst/node-installer/releases/tag/v2.2.3) · [Manuale](https://github.com/hashburst/node-installer/blob/0a5587346ea01c4a636a6d48a0e72d5735ac4de2/docs/operations/INSTALLER-v2.2.3-PRODUCTIVE.md)

Commit `0a5587346ea01c4a636a6d48a0e72d5735ac4de2`

`release-payload.json` SHA-256 `e607dcdc4313841b129e7f44fbbb62cdf421aefd9d8ff5fe737808f71dc5b571`

## 1. Scegli il profilo

Usa un host Linux dedicato con systemd, Git, Python 3.10 o successivo e cryptography. Preserva servizi, identità e ledger esistenti. Verifica di poter ripristinare i dati interessati.

Entrambi i profili avviano un osservatore HVM mainnet e Web3 locale. Scegli observer per seguire HVM. Scegli full-node solo dopo l’ammissione indipendente a HB-TEP e la connessione allo storage privato. Entrambi i profili escludono il ruolo di validazione.

## 2. Verifica la distribuzione

Salva gli 11 asset della release in una nuova directory. Escludi i due archivi sorgente automatici di GitHub. Usa una copia Git pulita e fidata al commit della release. Conferma commit, impronta dell’autorità e digest di release-payload.json con l’operatore su un canale indipendente.

In una nuova sessione Bash, imposta SIGNED con il percorso assoluto degli asset e APPROVED_PAYLOAD_SHA256 con il digest approvato. Dalla radice del repository, stage verifica le due firme Ed25519 e l’inventario. Scrive staged.json in una directory privata e lascia i servizi invariati. Fermati a ogni errore.

~~~bash
set -eu
COMMIT=0a5587346ea01c4a636a6d48a0e72d5735ac4de2
test "$(git rev-parse 'refs/tags/v2.2.3^{commit}')" = "$COMMIT"
test "$(git rev-parse HEAD)" = "$COMMIT"
test -z "$(git status --porcelain)"
test "$APPROVED_PAYLOAD_SHA256" = e607dcdc4313841b129e7f44fbbb62cdf421aefd9d8ff5fe737808f71dc5b571
PRIVATE_STAGE="$(mktemp -d)"
python3 -I -B bin/hb-v223-productive stage --commit "$COMMIT" \
  --approved-payload-sha256 "$APPROVED_PAYLOAD_SHA256" \
  --directory "$SIGNED" --stage-parent "$PRIVATE_STAGE"
~~~

## 3. Conferma l’ammissione del nodo

Segui il manuale operativo per predisporre identità dell’osservatore, utente dedicato, ledger, bootnode approvati, hvm.json, site.json e altezza minima finalizzata. Ogni macchina richiede una propria identità. Conserva l’ingresso esistente e le chiavi private dove si trovano.

Per full-node, il lettore locale su 48009 deve restituire iscrizioni aggiornate dal ledger per il nodo locale e almeno un peer remoto ammesso. Verifica HB Files con IPFS privato su 8091 e l’aggregatore su 8094. Un registro statico o un checkpoint di test non autorizzano il passaggio. Mantieni privati i servizi interni. Due peer possono scambiarsi messaggi. Inoltrare il traffico non attribuisce un voto. La finalizzazione richiede il quorum dei validator certificati. Il mining richiede un’attivazione separata.

## 4. Avvia la macchina autorizzata

Questo comando modifica la macchina di destinazione. Prosegui nella stessa sessione solo dopo l’approvazione del sito. Imposta SITE_SHA256 con il digest di site.json autorizzato in modo indipendente. Se il nodo è gestito dall’operatore, segui la sua procedura ed evita un secondo avvio.

Dopo l’esito positivo verifica profilo, altezza ed entrambi i servizi in /opt/hashburst-v223-$COMMIT/activated.json. Controlla separatamente lo stato corrente. In caso di interruzione esamina le unità dedicate e lo stato conservato prima di riprovare. Non cancellare il ledger per risolvere un errore.

~~~bash
set -eu
test "$(git rev-parse HEAD)" = "$COMMIT"
test -z "$(git status --porcelain)"
sudo /usr/bin/python3 -I -B bin/hb-v223-productive activate \
  --directory "$SIGNED" --commit "$COMMIT" \
  --approved-payload-sha256 "$APPROVED_PAYLOAD_SHA256" --site-sha256 "$SITE_SHA256"
~~~

## 5. Wallet, migrazione e mining

La creazione di un wallet non conferisce l’ammissione alla rete né garantisce HBT. Gli utenti esistenti usano un trasferimento individuale cifrato. Custodisci localmente i segreti del wallet. Non caricare su pagine pubbliche keystore, frasi di recupero o elenchi di vecchie credenziali.

La release include il catalogo dei provider RainbowMiner. I binari di terzi richiedono verifiche separate. Mining, pagamenti, rotazione delle credenziali e automazione AI richiedono decisioni specifiche dell’operatore.
