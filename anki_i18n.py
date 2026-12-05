# SPDX-License-Identifier: AGPL-3.0-or-later
"""Anki UI messages. Chinese source text, English fallback, no card-data translation.

Keep messages unrendered across the worker/UI queue so a language change also
updates pending progress and errors. Korean keeps its existing review buttons;
new account/sync controls fall back to English until a Korean catalog is added.
"""
from dataclasses import dataclass, field


ENGLISH = {
    'Anki · 账户与牌组': 'Anki · Account & Decks',
    '正在读取内置牌库…': 'Opening the embedded collection…',
    '重新读取内置牌库': 'Reload embedded collection',
    '仅操作 DeskCal 独立牌库。同步的是账号的全部牌组，不只是当前选择的牌组。':
        "Only DeskCal’s independent collection is used. Sync includes ALL decks in your account, not just the selected deck.",
    'AnkiWeb：': 'AnkiWeb: ',
    '已使用 Windows 加密保存登录': 'Sign-in saved with Windows encryption',
    '本次登录仅在当前进程内有效': 'Signed in for this session only',
    '立即同步牌库和媒体': 'Sync collection & media now',
    '退出本机登录': 'Sign out on this device',
    'AnkiWeb 邮箱': 'AnkiWeb email',
    '密码（不会保存）': 'Password (never saved)',
    '记住登录（Windows 加密令牌）': 'Remember sign-in (Windows-encrypted token)',
    '登录 AnkiWeb': 'Sign in to AnkiWeb',
    '登录本身不会上传或下载数据。': 'Signing in does not upload or download any data.',
    '上次完整同步：': 'Last complete sync: ',
    '取消正在进行的同步': 'Cancel current sync',
    '需要全量同步：请选择保留哪一端。覆盖不是合并，取消不会执行覆盖。':
        'Full sync required: choose which copy to keep. This REPLACES data, not merges it. Cancel to leave both copies unchanged.',
    '从 AnkiWeb 下载（覆盖 DeskCal）': 'Download from AnkiWeb (replace DeskCal)',
    '上传 DeskCal（覆盖 AnkiWeb）': 'Upload DeskCal (replace AnkiWeb)',
    '取消本次全量同步': 'Cancel full sync',
    '学习牌组': 'Study deck',
    '导入牌组 (.apkg)…': 'Import decks (.apkg)…',
    '导出全部牌组和学习进度…': 'Export all decks & study progress…',
    'AnkiWeb 的变更会在其他客户端下次同步时生效。退出登录不删除本地牌库。':
        'AnkiWeb changes affect other clients on their next sync. Signing out does not delete the local collection.',
    '请输入 AnkiWeb 邮箱和密码': 'Enter your AnkiWeb email and password.',
    '更换 AnkiWeb 账号': 'Change AnkiWeb account',
    '此内置牌库曾用于 {bound}。\n\n更换账号后将要求重新选择全量同步方向，可能覆盖本地或另一账号的云端牌库。\n是否继续登录 {username}？':
        'This embedded collection was previously used with {bound}.\n\nChanging accounts requires choosing a full-sync direction again and may replace the local collection or the other account’s cloud collection.\nContinue signing in as {username}?',
    '将用 DeskCal 的全部牌库覆盖 AnkiWeb，云端独有的卡片和学习进度可能丢失。\n\n这也会影响手机和其他客户端的后续同步。建议先在其他客户端完成同步并备份。\n\n确定上传覆盖吗？':
        'The ENTIRE DeskCal collection will REPLACE AnkiWeb. Cards and study progress that exist only in the cloud may be lost.\n\nThis also affects future syncs on your phone and other clients. Sync and back up those clients first.\n\nUpload and replace AnkiWeb?',
    '将用 AnkiWeb 的全部牌库覆盖 DeskCal，内置牌库独有的卡片和学习进度可能丢失。\n\n操作前会备份本地牌库；自动备份不包含媒体，媒体仍按 Anki 的正常双向规则同步。\n\n确定下载覆盖吗？':
        'The ENTIRE AnkiWeb collection will REPLACE DeskCal. Cards and study progress that exist only in DeskCal may be lost.\n\nThe local collection will be backed up first. Automatic backups do not include media; media still follows Anki’s normal two-way sync rules.\n\nDownload and replace DeskCal?',
    '确认全量同步方向': 'Confirm full-sync direction',
    '内置 Anki 暂不可用': 'Embedded Anki is unavailable',
    '正在打开内置 Anki…': 'Opening embedded Anki…',
    '重试': 'Retry',
    '缺少内置卡片组件，请重新安装；源码版请先准备宿主和卡片资源':
        'Bundled card components are missing. Reinstall DeskCal; source users must prepare the host and reviewer assets first.',
    '卡片渲染器未就绪，请检查安装组件': 'Card renderer is not ready. Check the installed components.',
    '请重试；内置牌库与原 Anki 完全独立': 'Please retry. The embedded collection is separate from your external Anki collection.',
    '{message}（{code}）': '{message} ({code})',
    '无法读取内置牌库（{code}）': 'Could not open the embedded collection ({code}).',
    '操作未完成（{code}），请重试': 'Operation did not finish ({code}). Please retry.',
    '正在处理同步请求…': 'Processing sync request…',
    '请重新读取内置牌库': 'Please reload the embedded collection.',
    '正在取消同步…': 'Cancelling sync…',
    '导入到 DeskCal 独立牌库': 'Import into DeskCal’s independent collection',
    'Anki 牌组包': 'Anki deck package',
    '导出全部牌组及学习进度': 'Export all decks and study progress',
    '缺少内置卡片组件，请检查安装文件': 'Bundled card components are missing. Check the installation.',
    '卡片渲染器未就绪': 'Card renderer is not ready',
    '欢迎使用内置 Anki': 'Welcome to embedded Anki',
    '当前牌组没有待学卡片': 'No cards due in this deck',
    '在齿轮设置中登录 AnkiWeb 同步，或导入 .apkg 牌组': 'Open gear settings to sign in and sync AnkiWeb, or import an .apkg deck.',
    '在齿轮设置中切换牌组，或稍后继续学习': 'Choose another deck in gear settings, or study again later.',
    '请确认同步方向': 'Choose a sync direction',
    '在齿轮设置中确认或取消全量同步': 'Confirm or cancel full sync in gear settings.',
    '当前牌库无法复习': 'This collection cannot be reviewed',
    '新卡 {new} · 学习 {learning} · 复习 {review}': 'New {new} · Learning {learning} · Review {review}',
    '正在同步…': 'Syncing…',
    '正在处理…': 'Working…',
    '缺少内置 Anki 内核；源码版请安装 requirements-anki.txt 中的依赖':
        'Embedded Anki core is missing. Source users must install requirements-anki.txt.',
    '内置内核版本不匹配，请安装 anki=={version}': 'Embedded core version mismatch. Install anki=={version}.',
    '复习已失效，请重新读取内置牌库': 'Review session expired. Reload the embedded collection.',
    '请先在设置中确认或取消全量同步': 'Confirm or cancel full sync in settings first.',
    '这张卡片已更新，未重复提交评分': 'This card has changed. The rating was not submitted again.',
    '此牌库使用自定义排程 JavaScript，内置模式暂不支持；请勿在此评分':
        'This collection uses custom scheduling JavaScript, which embedded mode does not support. Do not rate cards here.',
    '此牌库使用旧排程，请先在官方 Anki 中升级后同步': 'This collection uses an old scheduler. Upgrade it in official Anki before syncing.',
    '无效评分': 'Invalid rating',
    '牌组不存在': 'Deck not found',
    '请选择 .apkg 牌组包；不直接打开外部牌库文件': 'Choose an .apkg deck package. External collection files are not opened directly.',
    '牌组导入完成': 'Deck import complete',
    '导出文件必须使用 .apkg 扩展名': 'The export filename must end in .apkg.',
    '目标文件已存在，请选择新文件名，避免覆盖': 'The file already exists. Choose a new filename to avoid overwriting it.',
    '已导出全部牌组（含媒体和学习进度）': 'All decks exported, including media and study progress.',
    'AnkiWeb 返回的同步地址不受支持，已停止传递登录令牌': 'AnkiWeb returned an unsupported sync address. The sign-in token was not forwarded.',
    '登录记录无效，请重新登录': 'Invalid sign-in record. Sign in again.',
    '旧登录文件也无法删除，请检查数据目录权限': 'The old sign-in file could not be removed either. Check data-folder permissions.',
    '同步已取消': 'Sync cancelled',
    '{phase}（{transferred:.1f} / {total:.1f} MiB）': '{phase} ({transferred:.1f} / {total:.1f} MiB)',
    '请重新读取内置牌库；未自动重试覆盖操作': 'Reload the embedded collection. No replacement operation was retried automatically.',
    'AnkiWeb 登录已失效或账号密码不正确，请重新登录': 'AnkiWeb sign-in expired or the email/password was incorrect. Sign in again.',
    '网络连接失败，请检查网络后重试': 'Network connection failed. Check your connection and retry.',
    'AnkiWeb 拒绝此次同步，请稍后重试或检查客户端版本': 'AnkiWeb rejected this sync. Retry later or check your client version.',
    '同步未完成（{code}），请重试；未自动重试任何覆盖操作': 'Sync did not finish ({code}). Please retry. No replacement operation was retried automatically.',
    '牌库已同步，但媒体尚未全部完成。': 'The collection synced, but media is not complete. ',
    '此牌库曾用于另一账号，请先确认更换账号': 'This collection was used with another account. Confirm the account change first.',
    '正在登录 AnkiWeb…': 'Signing in to AnkiWeb…',
    '正在备份内置牌库…': 'Backing up the embedded collection…',
    '登录成功；点击“立即同步”开始同步': 'Signed in. Click “Sync collection & media now” to start syncing.',
    '已退出本机登录；内置牌库保留': 'Signed out on this device. The embedded collection was kept.',
    '正在同步媒体…': 'Syncing media…',
    '媒体 · {progress}': 'Media · {progress}',
    'AnkiWeb 牌库与媒体同步完成': 'AnkiWeb collection and media sync complete',
    '牌库与媒体同步完成，但无法保存本机同步时间，请检查数据目录权限':
        'Collection and media synced, but the local sync time could not be saved. Check data-folder permissions.',
    '请先在设置中登录 AnkiWeb': 'Sign in to AnkiWeb in settings first.',
    '正在同步牌库…': 'Syncing collection…',
    '需要全量同步；请选择保留哪一端的数据，或取消': 'Full sync required. Choose which copy to keep, or cancel.',
    '未知的同步状态，已停止；未选择任何覆盖方向': 'Unknown sync state. Stopped without choosing any replacement direction.',
    '同步确认已失效，请重新发起同步': 'Sync confirmation expired. Start sync again.',
    '正在上传到 AnkiWeb…': 'Uploading to AnkiWeb…',
    '正在从 AnkiWeb 下载…': 'Downloading from AnkiWeb…',
    '已取消全量同步；未执行覆盖': 'Full sync cancelled. No data was replaced.',
    '此系统不支持 Windows 安全存储；请使用仅本次登录': 'Windows secure storage is not available on this system. Use session-only sign-in.',
    '无法使用 Windows 安全存储，请重新登录或取消“记住登录”': 'Windows secure storage failed. Sign in again or turn off “Remember sign-in”.',
    '已保存的登录无法读取，请重新登录（不会保存密码）': 'Saved sign-in could not be read. Sign in again (passwords are never saved).',
    '无法保存登录令牌；当前登录仍可使用': 'Could not save the sign-in token. You can still use this session.',
    '无法删除已保存的登录，请检查数据目录权限': 'Could not remove saved sign-in. Check data-folder permissions.',
    '评分间隔和内核进度语言将在下次启动 DeskCal 时更新；无需现在退出。':
        'Rating intervals and native sync progress will use the new language next time you start DeskCal. No need to exit now.',
}


@dataclass(frozen=True)
class Message:
    source: str
    values: dict = field(default_factory=dict)

    def __str__(self):
        return text('zh', self)


def message(source, **values):
    return Message(source, values)


def text(language, value):
    """Translate only application messages, never arbitrary deck/template data."""
    if isinstance(value, Exception):
        value = value.args[0] if value.args else ''
    if isinstance(value, Message):
        template = value.source if language == 'zh' else ENGLISH.get(value.source, value.source)
        values = {key: text(language, item) if isinstance(item, Message) else item
                  for key, item in value.values.items()}
        return template.format(**values)
    if isinstance(value, (tuple, list)):
        return ''.join(text(language, item) for item in value)
    value = str(value or '')
    if language == 'zh':
        return value
    # Compound credential warnings contain independently translated lines.
    return ENGLISH.get(value, '\n'.join(ENGLISH.get(line, line) for line in value.split('\n')))
