## DeskCal with Anki 1.4.1 · English UI / 英文适配

Choose **⚙ → Language → English**. Anki account/deck settings, sign-in, sync stages and cancellation, full-sync safety confirmations, import/export dialogs, empty/unavailable screens and errors now follow your interface language. Longer English controls wrap. Chinese remains available; existing Korean review buttons are unchanged, with English fallback for the new account controls.

在原齿轮设置中选择 **English**，即可使用英文 Anki 界面。卡片内容、模板、牌组名、学习记录及个人数据不翻译、不修改。

UI text switches immediately. If the embedded collection is already open, native rating intervals and native sync progress use the new language **on the next launch**, as in official Anki. Settings explain this; DeskCal does not reopen a live collection, discard undo history or force a restart just to change language.

## 下载 / Downloads

- **`DeskCal-1.4.1-Setup.exe`**: recommended per-user installer; no administrator access required.
- **`DeskCal-1.4.1-windows-x64.zip`**: portable build; extract and run `DeskCal/DeskCal.exe`.
- Both files have accompanying **SHA-256** checksums.

No separate Python, Anki or AnkiConnect installation is needed. **Microsoft WebView2 Runtime** is still required (normally present on Windows 11). This is an unsigned community build, not an official Anki release; Windows SmartScreen may show a warning.

## 自动更新 / Updating

Existing installed copies check only **Z3O1/DeskCal** and can discover 1.4.1 through the existing daily update check, when enabled. Open gear settings and use the update button when offered. Portable/source copies open the release download page. Publishing this release does not silently install it or change your running copy.

已发布到原有自动更新源；启用每日检查的安装版会发现新版，由你点击更新。便携版需下载替换程序文件。若手动运行安装器，请先自行退出旧 DeskCal；安装器不会强制关闭、自动启动或重启 DeskCal / 外部 Anki。

Existing events/timetable, the independent embedded collection, media, encrypted sign-in files and data junctions are preserved. Uninstalling does not delete personal data. The per-user installation remains separate at `AppData\Local\Programs\DeskCal-Anki`.

## 同步安全 / Sync safety

- The embedded collection is separate from your external Anki profile. No external personal collection is opened or modified directly.
- AnkiWeb sync affects **the entire account collection**, not just the selected study deck, and affects other clients on their next sync.
- Full upload/download still requires explicitly choosing a direction and a second, **default-cancel** confirmation. Upload replaces AnkiWeb; download replaces DeskCal. Local backups precede replacement; automatic backups exclude media.
- Passwords are never saved. Optional remembered sessions use Windows user-bound DPAPI encryption.

## 验证边界与来源 / Verification & source

Only static source/catalog inspection and GitHub-hosted compilation/package-integrity checks were performed. **No tests, GUI/application/installer execution, real login/sync or local deployment were performed.** Final Windows UI/rendering acceptance is not claimed. Desktop Anki add-ons are not loaded; card editing and plugin management are not provided.

Built from this release’s source using the repository’s Windows build and Setup workflows. ZIP/Setup include source, licenses, upstream Anki source and separate build/package provenance. Original DeskCal MIT notices are retained; the embedded integration and combined distribution are **AGPL-3.0-or-later**.
