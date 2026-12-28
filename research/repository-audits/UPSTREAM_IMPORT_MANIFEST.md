# Upstream Import Manifest

Import date: 2026-12-28
Destination: KitvisetLabs/LiMeiHua-Money-Infrastructure-Research
Upstream account: kanutsanan1988

The following selected source files were copied into upstream-snapshots. They are source snapshots for review and integration, not full repository mirrors.

| Upstream repository | Branch | Upstream tree commit | Imported files |
|---|---|---|---|
| Forex-Auto-Trading-MetaAPI-Skill-for-OpenClaw-by-Kanutsanan-Pongpanna | main | c19f1e6440402872c62ac808e4414ee1f0c9aa5c | LICENSE; Pytron Engine SKILL.md; auto_trader.py; live_executor.py; trade_guard.py |
| LiMeiHua-Taproot-Payment-Gateway | master | 87fc98be15dd688190cc9d0129130914794553eb | LICENSE; backend/server.js |
| LiMeiHua-Create-Taproot-Assets-WP-Plugin | main | 76ab29e69f2a55d672c205a9bc9515e5ab6d1d0c | LICENSE; includes/class-taproot-api.php |
| LiMeiHua-Lightning-Wallet | master | de060a66d980a1b48bfcb04cc774897e035c5e26 | LICENSE; backend/server.js |
| LiMeiHua-Lightning-Node | master | e305ce4fe4807ea85ca1d32f0c444a4d49407443 | LICENSE; backend/server.js |
| LiMeiHua-Lightning-Wallet-in-WorldApp | master | 8ad32071940353d7028c48ad4a03124bcb6ddc66 | LICENSE; backend/server.js |
| LiMeiHua-Taproot-All-Bridge | master | f2d469820ccabe8e89451b7a97bbab3786f7d1c7 | LICENSE; contracts/TaprootBridge.sol; backend/relayer.js |
| KanutsananFX-Application | main | 408cd54a7d63a9ed7868999ac7b7935e53a69504 | app/services/metaapi.ts |
| LiMeiHua-Lightning-Exchange-Atomic-Swap | main | a8fbb444ee054bd98d9af84bbe65f630ab0f16e3 | LICENSE; web-service/server/index.ts; client Exchange and Liquidity pages |
| LiMeiHua-Taproot-Airdrop-in-WorldApp | master | a220524956cc795bf4e670d036380b78fdc588d7 | LICENSE; backend/server.js |
| LiMeiHua-Taproot-Airdrop-Zone | master | 8a6025eb7bdb85f4bfbb1cf139afd289aed654f2 | LICENSE; backend/server.js |
| LiMeiHua-Create-Taproot-Assets | main | 4db67f21e5d9e94464c2e97db650a55200673ad7 | server/taprootAssets.ts; server/routers.ts |

## License and rights

Copied projects with retained LICENSE files remain governed by their upstream licenses, not automatically by the destination Apache-2.0 license. Forex Auto Trading declares MIT No Attribution. KanutsananFX-Application and LiMeiHua-Create-Taproot-Assets had no root LICENSE in the inspected tree; their copied files are retained for review only pending owner rights confirmation. Third-party SDKs, APIs, datasets, and assets retain their own terms.

## Import limitations

Only selected entry points and high-risk paths were imported. The Forex repository has more than 1,700 file entries and Atomic Swap has hundreds; neither is fully mirrored. Transitive dependencies, full UI assets, migrations, deployment files, and every test suite have not been imported. Imported files have not yet been compiled or tested in this destination. Compare upstream SHAs before refreshing and never overwrite local integration work silently.