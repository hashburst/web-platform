# HashBurst Node Installer v2.2.3

[GitHub](https://github.com/hashburst/node-installer/releases/tag/v2.2.3) · [Manual](https://github.com/hashburst/node-installer/blob/0a5587346ea01c4a636a6d48a0e72d5735ac4de2/docs/operations/INSTALLER-v2.2.3-PRODUCTIVE.md)

Commit `0a5587346ea01c4a636a6d48a0e72d5735ac4de2`

`release-payload.json` SHA-256 `e607dcdc4313841b129e7f44fbbb62cdf421aefd9d8ff5fe737808f71dc5b571`

## 1. Choose a profile

Use a dedicated Linux host with systemd, Git, Python 3.10+ and cryptography. Protect existing services, identities and ledger state. Confirm a tested recovery path for affected data.

Both profiles start an HVM mainnet observer and a local Web3 interface. Choose observer to follow HVM. Choose full-node only after independent admission to HB-TEP and connection to private storage. Neither profile grants validator rights.

## 2. Verify the release

Save all 11 release assets in a new directory. Exclude GitHub’s two automatic source archives. Use a clean, trusted checkout at the release commit. Confirm the commit, authority fingerprint and release-payload.json digest with your operator through an independent channel.

In a new Bash session, set SIGNED to the absolute asset directory and APPROVED_PAYLOAD_SHA256 to the approved digest. From the checkout root, stage verifies both Ed25519 signatures and the inventory. It writes staged.json in a private generation and leaves services unchanged. Stop on any error.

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

## 3. Confirm site admission

Follow the operations manual to provision the observer identity, dedicated account, ledger, approved bootnodes, hvm.json, site.json and minimum finalized height. Each host needs its own identity. Keep existing ingress and all private keys in place.

For full-node, the local reader on 48009 must report fresh ledger-backed membership, including this node and an admitted remote peer. Verify HB Files with private IPFS on 8091 and the aggregator on 8094. A static peer list or a test checkpoint cannot authorize this step. Keep internal services private. Two peers can exchange messages. A relay does not acquire a vote by forwarding traffic. Ledger finality requires a quorum of the certified validator set. Mining requires separate activation.

## 4. Start the approved host

This command modifies the target. Continue in the same shell only after site approval. Set SITE_SHA256 to the independently authorized digest of site.json. For a managed installation use the operator’s provisioning process and skip a second activation.

After a successful exit inspect /opt/hashburst-v223-$COMMIT/activated.json for the intended profile, height and both services. Check current health separately. On interruption inspect the dedicated units and retained state before retrying. Never delete the ledger to clear a failure.

~~~bash
set -eu
test "$(git rev-parse HEAD)" = "$COMMIT"
test -z "$(git status --porcelain)"
sudo /usr/bin/python3 -I -B bin/hb-v223-productive activate \
  --directory "$SIGNED" --commit "$COMMIT" \
  --approved-payload-sha256 "$APPROVED_PAYLOAD_SHA256" --site-sha256 "$SITE_SHA256"
~~~

## 5. Wallets, migration and mining

Creating a wallet does not grant peer admission or guarantee HBT. Existing holders use an individual encrypted handoff. Keep wallet secrets local. Never upload a keystore, recovery phrase or legacy credential list to a public page.

The release includes a RainbowMiner provider catalog. Third-party binaries require separate verification. Mining, payouts, credential rotation and AI automation require their own operator decisions.
