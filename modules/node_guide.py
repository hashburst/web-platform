"""Build the English explorer guide and both native site translations offline."""
from pathlib import Path
from html import escape
import argparse

BASE = Path(__file__).resolve().parents[1]
REPO = "https://github.com/hashburst/node-installer"
TAG = "v2.2.3"
COMMIT = "0a5587346ea01c4a636a6d48a0e72d5735ac4de2"
DIGEST = "e607dcdc4313841b129e7f44fbbb62cdf421aefd9d8ff5fe737808f71dc5b571"
GUIDE = f"{REPO}/blob/{COMMIT}/docs/operations/INSTALLER-v2.2.3-PRODUCTIVE.md"
RELEASE = f"{REPO}/releases/tag/{TAG}"
VERIFY = r'''set -eu
COMMIT=0a5587346ea01c4a636a6d48a0e72d5735ac4de2
test "$(git rev-parse 'refs/tags/v2.2.3^{commit}')" = "$COMMIT"
test "$(git rev-parse HEAD)" = "$COMMIT"
test -z "$(git status --porcelain)"
test "$APPROVED_PAYLOAD_SHA256" = e607dcdc4313841b129e7f44fbbb62cdf421aefd9d8ff5fe737808f71dc5b571
PRIVATE_STAGE="$(mktemp -d)"
python3 -I -B bin/hb-v223-productive stage --commit "$COMMIT" \
  --approved-payload-sha256 "$APPROVED_PAYLOAD_SHA256" \
  --directory "$SIGNED" --stage-parent "$PRIVATE_STAGE"'''
START = r'''set -eu
test "$(git rev-parse HEAD)" = "$COMMIT"
test -z "$(git status --porcelain)"
sudo /usr/bin/python3 -I -B bin/hb-v223-productive activate \
  --directory "$SIGNED" --commit "$COMMIT" \
  --approved-payload-sha256 "$APPROVED_PAYLOAD_SHA256" --site-sha256 "$SITE_SHA256"'''

# Both languages share the same operations, release links and commands.
def content(it):
    def tr(en, ita):
        return ita if it else en
    return [
        (tr("Choose a profile", "Scegli il profilo"),
         tr("Use a dedicated Linux host with systemd, Git, Python 3.10+ and cryptography. Protect existing services, identities and ledger state. Confirm a tested recovery path for affected data.",
            "Usa un host Linux dedicato con systemd, Git, Python 3.10 o successivo e cryptography. Preserva servizi, identità e ledger esistenti. Verifica di poter ripristinare i dati interessati."),
         tr("Both profiles start an HVM mainnet observer and a local Web3 interface. Choose observer to follow HVM. Choose full-node only after independent admission to HB-TEP and connection to private storage. Neither profile grants validator rights.",
            "Entrambi i profili avviano un osservatore HVM mainnet e Web3 locale. Scegli observer per seguire HVM. Scegli full-node solo dopo l’ammissione indipendente a HB-TEP e la connessione allo storage privato. Entrambi i profili escludono il ruolo di validazione."), ""),
        (tr("Verify the release", "Verifica la distribuzione"),
         tr("Save all 11 release assets in a new directory. Exclude GitHub’s two automatic source archives. Use a clean, trusted checkout at the release commit. Confirm the commit, authority fingerprint and release-payload.json digest with your operator through an independent channel.",
            "Salva gli 11 asset della release in una nuova directory. Escludi i due archivi sorgente automatici di GitHub. Usa una copia Git pulita e fidata al commit della release. Conferma commit, impronta dell’autorità e digest di release-payload.json con l’operatore su un canale indipendente."),
         tr("In a new Bash session, set SIGNED to the absolute asset directory and APPROVED_PAYLOAD_SHA256 to the approved digest. From the checkout root, stage verifies both Ed25519 signatures and the inventory. It writes staged.json in a private generation and leaves services unchanged. Stop on any error.",
            "In una nuova sessione Bash, imposta SIGNED con il percorso assoluto degli asset e APPROVED_PAYLOAD_SHA256 con il digest approvato. Dalla radice del repository, stage verifica le due firme Ed25519 e l’inventario. Scrive staged.json in una directory privata e lascia i servizi invariati. Fermati a ogni errore."), VERIFY),
        (tr("Confirm site admission", "Conferma l’ammissione del nodo"),
         tr("Follow the operations manual to provision the observer identity, dedicated account, ledger, approved bootnodes, hvm.json, site.json and minimum finalized height. Each host needs its own identity. Keep existing ingress and all private keys in place.",
            "Segui il manuale operativo per predisporre identità dell’osservatore, utente dedicato, ledger, bootnode approvati, hvm.json, site.json e altezza minima finalizzata. Ogni macchina richiede una propria identità. Conserva l’ingresso esistente e le chiavi private dove si trovano."),
         tr("For full-node, the local reader on 48009 must report fresh ledger-backed membership, including this node and an admitted remote peer. Verify HB Files with private IPFS on 8091 and the aggregator on 8094. A static peer list or a test checkpoint cannot authorize this step. Keep internal services private. Two peers can exchange messages. A relay does not acquire a vote by forwarding traffic. Ledger finality requires a quorum of the certified validator set. Mining requires separate activation.",
            "Per full-node, il lettore locale su 48009 deve restituire iscrizioni aggiornate dal ledger per il nodo locale e almeno un peer remoto ammesso. Verifica HB Files con IPFS privato su 8091 e l’aggregatore su 8094. Un registro statico o un checkpoint di test non autorizzano il passaggio. Mantieni privati i servizi interni. Due peer possono scambiarsi messaggi. Inoltrare il traffico non attribuisce un voto. La finalizzazione richiede il quorum dei validator certificati. Il mining richiede un’attivazione separata."), ""),
        (tr("Start the approved host", "Avvia la macchina autorizzata"),
         tr("This command modifies the target. Continue in the same shell only after site approval. Set SITE_SHA256 to the independently authorized digest of site.json. For a managed installation use the operator’s provisioning process and skip a second activation.",
            "Questo comando modifica la macchina di destinazione. Prosegui nella stessa sessione solo dopo l’approvazione del sito. Imposta SITE_SHA256 con il digest di site.json autorizzato in modo indipendente. Se il nodo è gestito dall’operatore, segui la sua procedura ed evita un secondo avvio."),
         tr("After a successful exit inspect /opt/hashburst-v223-$COMMIT/activated.json for the intended profile, height and both services. Check current health separately. On interruption inspect the dedicated units and retained state before retrying. Never delete the ledger to clear a failure.",
            "Dopo l’esito positivo verifica profilo, altezza ed entrambi i servizi in /opt/hashburst-v223-$COMMIT/activated.json. Controlla separatamente lo stato corrente. In caso di interruzione esamina le unità dedicate e lo stato conservato prima di riprovare. Non cancellare il ledger per risolvere un errore."), START),
        (tr("Wallets, migration and mining", "Wallet, migrazione e mining"),
         tr("Creating a wallet does not grant peer admission or guarantee HBT. Existing holders use an individual encrypted handoff. Keep wallet secrets local. Never upload a keystore, recovery phrase or legacy credential list to a public page.",
            "La creazione di un wallet non conferisce l’ammissione alla rete né garantisce HBT. Gli utenti esistenti usano un trasferimento individuale cifrato. Custodisci localmente i segreti del wallet. Non caricare su pagine pubbliche keystore, frasi di recupero o elenchi di vecchie credenziali."),
         tr("The release includes a RainbowMiner provider catalog. Third-party binaries require separate verification. Mining, payouts, credential rotation and AI automation require their own operator decisions.",
            "La release include il catalogo dei provider RainbowMiner. I binari di terzi richiedono verifiche separate. Mining, pagamenti, rotazione delle credenziali e automazione AI richiedono decisioni specifiche dell’operatore."), "")
    ]


def markdown(it):
    body = ["# HashBurst Node Installer v2.2.3", f"[GitHub]({RELEASE}) · [{'Manuale' if it else 'Manual'}]({GUIDE})",
            f"Commit `{COMMIT}`", f"`release-payload.json` SHA-256 `{DIGEST}`"]
    for i, (title, first, second, command) in enumerate(content(it), 1):
        body.extend([f"## {i}. {title}", first, second])
        if command:
            body.append("~~~bash\n" + command + "\n~~~")
    return "\n\n".join(body) + "\n"


def page(it=False, portal=False):
    tr = lambda en, ita: ita if it else en
    lang = tr("en", "it")
    subtitle = tr("Full Node guide", "Guida al Full Node")
    home = "/hashburst/" if portal else "/"
    brand = "HashBurst Explorer" if portal else "HashBurst"
    switch = "" if portal else ('<a hreflang="en" href="index.html">English</a>' if it else
                                 '<a hreflang="it" href="it.html">Italiano</a>')
    headings = content(it)
    nav, sections = [], []
    for i, (title, first, second, cmd) in enumerate(headings, 1):
        nav.append(f'<a href="#step-{i}"><span>0{i}</span>{title}</a>')
        code = ""
        if cmd:
            label = tr("Show staging commands", "Mostra i comandi di verifica") if i == 2 else tr("Show activation command", "Mostra il comando di attivazione")
            code = f'<details><summary>{label}</summary><pre tabindex="0"><code>{escape(cmd)}</code></pre></details>'
        sections.append(f'<section id="step-{i}"><div class="num">0{i}</div><div><h2>{title}</h2><p>{first}</p><p>{second}</p>{code}</div></section>')
    style = (BASE/"modules/node-guide.css").read_text(encoding="utf-8")
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{subtitle} · v2.2.3 | HashBurst</title><meta name="referrer" content="no-referrer">
<style>{style}</style></head>
<body><header><div class="wrap"><a class="brand" href="{home}"><b aria-hidden="true">HB</b>{brand}</a>{switch}</div></header>
<main><div class="hero"><div class="wrap">
<div><small>NODE INSTALLER &nbsp; / &nbsp; LINUX</small><h1>{subtitle}</h1>
<p>{tr("From the signed download to the first health check.", "Dal download firmato alla prima verifica dei servizi.")}</p>
<div class="cta"><a class="primary" href="{RELEASE}">{tr("Get v2.2.3", "Scarica v2.2.3")}</a><a href="{GUIDE}">{tr("Operations manual","Manuale operativo")}</a></div></div>
<aside><small>{tr("RELEASE REFERENCE","RIFERIMENTI RELEASE")}</small><h2>v2.2.3 <em>PRODUCTIVE</em></h2>
<p>11 asset{tr("s","")} &nbsp; · &nbsp; 2 {tr("signatures","firme")} Ed25519</p>
<div class="label">Git commit</div><a class="hash" href="{REPO}/commit/{COMMIT}">{COMMIT}</a>
<div class="label">release-payload.json &nbsp; SHA-256</div><code class="hash">{DIGEST}</code></aside>
</div></div>
<div class="wrap layout"><nav aria-label="{tr("Guide","Guida")}"><small>{tr("ON THIS PAGE","IN QUESTA GUIDA")}</small>{"".join(nav)}</nav>
<article>{"".join(sections)}</article></div></main>
<footer><div class="wrap"><span>HashBurst · Node Installer v2.2.3</span><a href="{home}">{tr("Back to site","Torna al sito")}</a></div></footer></body></html>
'''


def targets():
    return {"sites/hashburst.io/node-guide/index.html":page(),
            "sites/hashburst.io/node-guide/it.html":page(True),
            "sites/blockchainapi.one/hashburst/node-guide/index.html":page(portal=True),
            "docs/NODE-GUIDE-EN.md":markdown(False),"docs/NODE-GUIDE-IT.md":markdown(True)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, body in targets().items():
        target = BASE / path
        if args.check:
            if target.read_bytes() != body.encode():
                raise SystemExit("Drift in " + path)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(body.encode())
