#!/usr/bin/env python3
"""Render or verify a Markdown catalog from tracked Git objects; never applies patches."""
from __future__ import annotations

import argparse
from collections import Counter
from email.header import decode_header, make_header
from email.utils import parsedate_to_datetime
import json
import port_evidence
import os
from pathlib import Path, PurePosixPath as P
import re
import subprocess
from urllib.parse import quote

ROOT = P("patches")
EVIDENCE_SCHEMA = 3
MARK = "<!-- generate_catalog.py: generated -->"
PREP = "patches/protonprep-valve-staging.sh"
MAKE = "Makefile.in"
MONO = "patches/wine-mono/prepare.sh"
CI = ".github/workflows/_job_build.yml"
MAIN = "Proton 準備スクリプトで指定"
MAKE_STATUS = "Makefile の対象ビルドで指定"
MONO_STATUS = "Wine-Mono 準備で指定"
WINE = "Proton 側は直接適用せず、Wine ピンの同一 blob を指定"
SKIP = "Proton 側で明示除外"
NONE = "標準経路での指定を確認できず"

DIR_PURPOSE = {
    "d7vk": "D7VK のコンパイラ互換性。準備スクリプトは D7VK のサブモジュールを対象にする。",
    "discordrpc": "Discord Rich Presence ブリッジのビルドとヘルパー連携。直下と helpers では適用経路が異なる。",
    "discordrpc/helpers": "Steam・UMU ヘルパーと Discord RPC ブリッジの連携。前処理は両ヘルパーを復元してから直下を順に処理する。",
    "dxvk": "DXVK の透過表示、スワップチェーン、全画面、HDR、個別ゲーム互換性。列挙順はスクリプト、説明順はファイル名。",
    "dxvk/disabled": "現在の DXVK 準備で適用しない保管分。スクリプトの説明では色空間インスタンス拡張対応は DXVK 側に取り込み済み。",
    "game-patches": "ゲーム固有の互換性と回避策。Proton の (2-4) セクションに残る説明や echo だけでは適用を意味しない。",
    "low_latency_layer": "Vulkan 低遅延レイヤーのライブラリ参照。前処理の対象は vklayers/low_latency_layer。",
    "lsteamclient": "Steam Input、オーバーレイ、Steam クライアント初期化。準備スクリプトは対象ファイルを復元し、直下のパッチを順に処理する。",
    "openvr": "OpenVR のビルド互換性。OpenVR サブモジュールに対する個別指定。",
    "pipewire": "PipeWire ALSA のチャネルマップ対応。Proton 準備スクリプトではなく Makefile のターゲットで指定。",
    "proton": "Proton 由来の Wine 向け互換性変更。ディレクトリ全体が一括適用されるわけではない。",
    "proton-ds5-haptic": "DualSense を中心とした音声・振動・HID とコントローラーの互換性。番号には欠番があり、glob の case 除外を先に適用する。Wine ピン側の系列と重なるものがある。",
    "vkd3d-proton": "D3D12 の表示待ちとエンジン判別まわり。VKD3D-Proton サブモジュールへの直下 glob。",
    "vrclient": "VR クライアントのビルド互換性。前処理は対象ファイルを復元してから直下を処理する。",
    "wine-hotfixes": "Wine に重ねる修正の保管ディレクトリ。カテゴリによって個別指定、直下 glob、Wine ピン側の指定が混在する。",
    "wine-hotfixes/bluetooth-le": "Bluetooth LE GATT / WinRT BLE。Wine ピンの適用後に直下 glob が存在し、同一 blob が両方で指定される例がある。winebth.sys は既定無効。",
    "wine-hotfixes/em-fixups": "EM-11 / Wine-Wayland の表示、入力、トレイ、カーソルなどの補正。直下 glob から case 除外を差し引く。",
    "wine-hotfixes/llvm-libc": "LLVM libc 環境向けの Linux 互換性。コメントだけでは Proton 側の適用を意味しない。",
    "wine-hotfixes/mta-certificate": "証明書プロパティの互換性。Proton 側の直接指定と Wine ピンの採用を区別する。",
    "wine-hotfixes/pending": "個別の Wine 修正・バックポート。名前が pending でも有効・無効は一律でなく、実際の指定を参照する。",
    "wine-hotfixes/qcap-dshow-fixes": "DirectShow の取り込み、Smart Tee、WoW64 のメディア型。Proton 側の直接指定と Wine ピンの採用を区別する。",
    "wine-hotfixes/wine-staging": "Wine Staging の手動再適用・リターゲット。Staging サブモジュールのパッチ自体はこの台帳に含めない。",
    "wine-hotfixes/wine-staging/d3drm-starwars": "D3DRM の手動 Staging ビルド補正。",
    "wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2": "DirectComposition 系の手動 Staging 再適用。通常の Staging セットから外し、リターゲット版を個別に組み込む。",
    "wine-hotfixes/wine-staging/kernel32-Debugger": "デバッガを起動するウィンドウステーションに関わる Staging 修正。",
    "wine-hotfixes/wine-staging/ntdll-Hide_Wine_Exports": "Wine バージョン情報の公開に関わる Staging 修正。",
    "wine-hotfixes/wine-staging/ntdll-ext4-case-folder": "ext4 の大文字小文字を区別しないディレクトリに関わる Staging 修正。",
    "wine-hotfixes/wine-staging/winecfg-Staging": "winecfg の Staging タブを既存の Input タブの後ろに組み込むリターゲット。",
    "wine-hotfixes/wine-staging/winedevice-Default_Drivers": "Wine 仮想デバイスの既定ドライバーに関わる Staging 修正。",
    "wine-hotfixes/wine-staging/winepulse-PulseAudio_Support": "PulseAudio 設定プローブの Staging 修正。DualSense 関連の先行変更を考慮したリターゲット。",
    "wine-hotfixes/wine-staging/winex11-Fixed-scancodes": "X11 のキーボードレイアウト・スキャンコードと winecfg の入力設定。補助デバッグ経路と標準経路は別。",
    "wine-hotfixes/wine-staging/winex11-Window_Style": "X11 のウィンドウ属性・スタイルに関わる Staging 修正。",
    "wine-hotfixes/wine-staging/winex11-ime-check-thread-data": "X11 IME でスレッド情報がない場合に対処する Staging 修正。",
    "wine-mono": "固定アーカイブから Wine-Mono と FNA を展開し、別々の作業先で適用。Makefile は準備済みマーカーと更新時刻を検査する。",
    "wine-mono/fna": "Wine-Mono 同梱 FNA への修正。Wine-Mono 本体を処理した後、wine-mono/FNA を作業先にする。",
    "wine-mono/tests": "Wine-Mono / FNA 用の検証フィクスチャ。通常ファイルはあるが、直下に .patch はない。",
    "wineopenxr": "WineOpenXR を Wine のビルドに統合する補正。前処理で WineOpenXR を処理し、Wine 配下へコピーする。",
}
TOPIC_BY_GROUP = {
    "d7vk": ("graphics",),
    "discordrpc": ("discord-rpc",),
    "dxvk": ("graphics", "vulkan"),
    "game-patches": ("game-compatibility",),
    "low_latency_layer": ("graphics", "vulkan", "latency"),
    "lsteamclient": ("steam-client",),
    "openvr": ("vr",),
    "pipewire": ("audio",),
    "proton-ds5-haptic": ("controller", "dualsense"),
    "vkd3d-proton": ("graphics", "vulkan", "d3d12"),
    "vrclient": ("vr",),
    "wine-mono": ("wine-mono",),
    "wineopenxr": ("xr",),
    "wine-hotfixes/bluetooth-le": ("bluetooth-le",),
    "wine-hotfixes/llvm-libc": ("llvm-libc",),
    "wine-hotfixes/mta-certificate": ("certificates",),
    "wine-hotfixes/qcap-dshow-fixes": ("media", "directshow"),
    "wine-hotfixes/wine-staging": ("wine-staging",),
}
PATH_TOPICS = {
    "winewayland.drv": "wayland", "winex11.drv": "x11", "winex11": "x11",
    "winepulse.drv": "audio", "xaudio2": "audio", "mmdevapi": "audio",
    "winebus.sys": "controller", "dinput": "controller", "xinput1_3": "controller",
    "mfmediaengine": "media", "mfplat": "media", "winedmo": "media",
    "winevulkan": "vulkan", "wined3d": "graphics", "dcomp": "graphics",
    "docs": "documentation",
}

def tags_for(path, files):
    group = path.parent.relative_to(ROOT).as_posix()
    tags = {tag for prefix, topics in TOPIC_BY_GROUP.items() if group == prefix or group.startswith(prefix + "/") for tag in topics}
    tags.update(topic for f in files for part in P(f).parts if (topic := PATH_TOPICS.get(part)))
    if any("tests" in P(f).parts for f in files):
        tags.add("changes-tests")
    return sorted(tags)

NOTES = {
    "discordrpc/0001-remove-darwin-syscall.patch": "表題は元のブリッジ追加を指すが、このファイルで確認できる差分は src/bridge-sc.c の Darwin 向け処理の整理に限られる。",
    "dxvk/layered-overlay-dxvk.patch": "ヘッダーの記述では透過は WINE_LAYERED_OVERLAY_ALPHA で有効化するオプトイン。この台帳では描画、X11/Wayland 差、入力透過を検証していない。",
    "dxvk/disabled/dxvk-enable-swapchain-colorspace-on-instance.patch": "準備スクリプトが DXVK 3c40ca1b への取り込みを記載。基準 DXVK での同等性はこの台帳では再検証していない。",
    "wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2/0062-dcomp-Implement-shared-visual-handle-for-the-same-proc-GE-retarget.patch": "前処理の説明では、Wine 側の子ウィンドウ描画との protocol.def の競合を避ける版。通常の Staging 一括処理ではなく手動の 0061 の後に入り、0065 は後段（前処理 375–382、509–515 行）。",
    "wine-hotfixes/wine-staging/winecfg-Staging/0001-winecfg-Add-staging-tab-for-CSMT-GE-retarget.patch": "前処理の説明では Wine 側の既存 Input タブと衝突しない並びに変更し、この版に Staging 0002–0005 を重ねる（前処理 516–526 行）。",
    "wine-hotfixes/wine-staging/winepulse-PulseAudio_Support/0001-winepulse.drv-Use-a-separate-mainloop-and-ctx-for-pu-GE-retarget.patch": "前処理の説明では先行する DualSense 系列 0022 の待機処理を維持するため PulseAudio プローブをリターゲット（前処理 527–534 行）。実機でのオーディオ動作は未確認。",
    "dxvk/black-desert-keep-fullscreen-on-focus-loss.patch": "前処理は Wine 側の対応するウィンドウ活性化パッチと対になると説明する（138–139 行）。DXVK 単体の設定でゲーム起動を保証しない。",
    "game-patches/multi-process-launcher-x11-fallback.patch": "準備スクリプトは意図的な無効化と Wine-Wayland の直接描画を理由に挙げている。描画動作は再検証していない。",
}

def cmd(repo, *args, data=None, check=True):
    proc = subprocess.run(["git", "-C", str(repo), *args], input=data,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=check)
    return proc if not check else proc.stdout

def tree(repo, rev, prefix="patches", dirs=False):
    args = ("ls-tree", "-rdz" if dirs else "-rz", rev, "--", prefix)
    for record in cmd(repo, *args).split(b"\0"):
        if record:
            meta, path = record.split(b"\t", 1)
            mode, kind, blob = meta.decode().split()
            yield mode, kind, blob, P(os.fsdecode(path))

def show(repo, rev, path):
    return cmd(repo, "show", f"{rev}:{path}")

def text(repo, rev, path):
    return show(repo, rev, path).decode(errors="replace").splitlines()

def code(s):
    return "`" + str(s).replace("`", "ʼ") + "`"

def link(label, target, line=None):
    return f"[{label}]({quote(str(target), safe='/.-_~')}{'#L'+str(line) if line else ''})"

def rel(start, target):
    return os.path.relpath(str(target), str(start))

def doc(p):
    return P("docs/patches", *p.relative_to(ROOT).parts)

def out_for(p):
    return doc(p).with_suffix(".md")

def line_link(rev, path, line):
    return f"[`{path}:{line}`]({gh('CaskPort/proton-ge-custom', rev, path, line)})"

def gh(repo, commit, path, line=None, tree=False):
    return f"https://github.com/{repo}/{'tree' if tree else 'blob'}/{commit}/{quote(str(path), safe='/.-_~')}" + (f"#L{line}" if line else "")

def lines_matching(lines, regex):
    return ((n, s, m) for n, s in enumerate(lines, 1) if (m := re.search(regex, s)))

def scan_prep(repo, rev, patches):
    src = text(repo, rev, PREP)
    refs, skip = {}, {}
    caveats = {}
    for n, s in enumerate(src, 1):
        line = s.strip()
        direct = re.match(r'(?:apply_patch|require_strict_wine_patch|patch\s+.*?[<-])\s*["\']?((?:\.\./)*patches/[^"\'\s]+\.patch)', line)
        glob = re.match(r'(?:apply_all_in_dir\s+["\']?|for patch in\s+)((?:\.\./)*patches/[^"\'\s;]+)', line)
        if direct:
            p = P(re.sub(r'^(?:\.\./)+', '', direct[1]))
            if p in patches:
                refs[p] = (MAIN, PREP, n)
        if glob:
            d = P(re.sub(r'^(?:\.\./)+', '', glob[1].removesuffix("/*.patch").rstrip("/")))
            local_skip = {}
            if line.startswith("for patch in "):
                for ns, stmt in enumerate(src[n:], n + 1):
                    if stmt.strip() == "done":
                        break
                    for name in re.findall(r'\*/([^|)\\\s]+\.patch)', stmt):
                        local_skip[d / name] = ns
            for p in patches:
                if p.parent == d:
                    if p in local_skip:
                        skip[p] = (PREP, local_skip[p])
                    else:
                        refs[p] = (MAIN, PREP, n)
        if "intentionally disabled" in line:
            for p in patches:
                if p.name in line:
                    skip[p] = (PREP, n)
    make = text(repo, rev, MAKE)
    for n, s in enumerate(make, 1):
        for p in patches:
            if f"/{p})" in s and "patch -d " in s:
                refs[p] = (MAKE_STATUS, MAKE, n)
            if p.parent == P("patches/discordrpc") and "find" in s and f'"{p.name}"' in s:
                refs[p] = (MAKE_STATUS, MAKE, n)
    mono_lines = text(repo, rev, MONO)
    for n, s in enumerate(mono_lines, 1):
        for p in patches:
            expect = {"patches/wine-mono": '"$patch_dir"/*.patch', "patches/wine-mono/fna": '"$patch_dir"/fna/*.patch'}.get(str(p.parent))
            if expect and "for patch_file" in s and expect in s:
                refs[p] = (MONO_STATUS, MONO, n)
    for n, _, m in lines_matching(src, r'bash scripts/apply-patches\.sh \|\| exit 1'):
        caveats["wine"] = n
    for n, _, m in lines_matching(src, r'winebth\.sys stays disabled'):
        caveats["bluetooth"] = n
    for n, _, m in lines_matching(src, r'colorspace instance-extension support is upstream'):
        caveats["dxvk"] = n
        for p in patches:
            if ROOT / "dxvk/disabled" in p.parents:
                skip[p] = (PREP, n)
    for n, _, m in lines_matching(text(repo, rev, CI), r'protonprep-valve-staging\.sh \|\| true'):
        caveats["ci"] = n
    aux = {}
    for path in ("patches/em10debug.sh", "patches/video-rework.sh", "scripts/pp-check.sh"):
        for n, s in enumerate(text(repo, rev, path), 1):
            if s.lstrip().startswith("#"):
                continue
            for p in patches:
                if str(p) in s or (
                    "apply_all_in_dir " in s and re.search(re.escape(str(p.parent)) + r'/?["\']', s)
                ) or (path == "patches/em10debug.sh" and f'{p.parent}/*.patch' in s):
                    aux.setdefault(p, []).append((path, n))
    return refs, skip, caveats, aux

def attrs(repo, p, raw):
    t = raw.decode(errors="replace")
    header = re.split(r"(?m)^(?:diff --git |Index: |---[ \t])", t, maxsplit=1)[0]
    # Only structured commit-message fields; never copy author or patch payload.
    m = re.search(r"(?m)^Subject:[ \t]*(.*(?:\n[ \t]+[^\r\n]*)*)", header)
    subject = " ".join(m[1].split()) if m else ""
    if subject:
        try:
            subject = str(make_header(decode_header(subject)))
        except (LookupError, UnicodeError):
            pass
        subject = re.sub(r"[\w.+%-]+@[\w.-]+\.[\w-]+", "[非表示]", subject)
    commit = re.search(r"(?m)^From ([0-9a-f]{40}) ", header)
    date_match = re.search(r"(?m)^Date:[ \t]*([^\r\n]+)", header)
    try:
        date = parsedate_to_datetime(date_match[1]).isoformat() if date_match else None
    except (TypeError, ValueError, OverflowError):
        date = None
    parsed = cmd(repo, "apply", "--numstat", "-z", "-", data=raw, check=False)
    if parsed.returncode:
        raise ValueError(f"cannot parse diff metadata: {p}: {parsed.stderr.decode(errors='replace')}")
    files = []
    tokens = iter(parsed.stdout.rstrip(b"\0").split(b"\0")) if parsed.stdout else iter(())
    for item in tokens:
        _, _, name = item.split(b"\t", 2)
        if name:
            files.append(os.fsdecode(name))
        else:
            files += [os.fsdecode(next(tokens)), os.fsdecode(next(tokens))]
    return subject, commit[1] if commit and commit[1] != "0" * 40 else "", date, list(dict.fromkeys(files)), len(re.findall(r"(?m)^@@ ", t))

def render(repo, rev, wine):
    all_tree = list(tree(repo, rev))
    patches = {p: sha for mode, kind, sha, p in all_tree if mode in ("100644", "100755") and p.suffix == ".patch"}
    dirs = {p for _, kind, _, p in tree(repo, rev, dirs=True) if kind == "tree"}
    inventory = validated_inventory(wine, wine_pin(repo, rev))
    port_defs = port_evidence.validate_ports(wine, inventory)
    refs, skips, caveats, aux = scan_prep(repo, rev, patches)
    rows, pages, metadata, port_rows = {}, {}, [], {}
    for p, sha in sorted(patches.items()):
        a = out_for(p)
        here = a.parent
        raw = show(repo, rev, p)
        subject, header_commit, header_date, files, hunks = attrs(repo, p, raw)
        matches = inventory.get(sha, [])
        wine_active = any(x["series_line"] for x in matches)
        status = refs[p][0] if p in refs else WINE if wine_active else SKIP if p in skips else NONE
        tags = tags_for(p, files)
        ports = port_evidence.routes_for(p, raw, port_defs) if status == NONE else None
        if ports is not None: port_rows[p] = ports
        rows[p] = (status, len(files), hunks)
        metadata.append(dict(source=str(p), page=doc(p).with_suffix(".md").relative_to(P("docs/patches")).as_posix(),
                             category=str(p.parent), tags=tags, subject=subject or None,
                             header_commit=header_commit or None, header_date=header_date, blob=sha,
                             configuration=status, proton_script_ref=list(refs[p][1:]) if p in refs else None,
                             proton_explicit_skip=list(skips[p]) if p in skips else None,
                             wine_blob_matches=matches, wine_port_routes=ports, touched_paths=files, hunks=hunks))
        output = [MARK, f"# {p.name}", "", link("ディレクトリの説明", "README.md") + " · " +
                  link("パッチ台帳", rel(here, P("docs/patches/README.md"))), "", "## 出典と意図", "",
                  f"- ファイル: {link(code(p), rel(here, p))} ([基準版]({gh('CaskPort/proton-ge-custom', rev, p)}))",
                  f"- カテゴリ（所属）: {code(p.parent)}",
                  f"- タグ（所属・変更パスから分類）: {', '.join(map(code, tags)) if tags else '未分類'}",
                  f"- 原文の表題: {code(subject) if subject else '不明（構造化された Subject ヘッダーなし）'}",
                  f"- ヘッダー記載のコミット ID: {code(header_commit) if header_commit else '不明（記載なし、またはゼロのプレースホルダー）'}",
                  f"- ヘッダー記載の日付: {code(header_date) if header_date else '不明'}",
                  f"- Git blob: {code(sha)}", "",
                  (f"**パッチの意図（表題の記述）:** {code(re.sub(r'^\[[^\]]+\]\s*', '', subject))}" if subject
                   else "**パッチの意図:** ヘッダーからは特定できない。ファイル名や変更パスは手がかりだが、意図と同一視しない。"),
                  "", "## 適用経路", "", f"**{status}**（設定の静的確認）。"]
        if p in refs:
            _, path, line = refs[p]
            output.append(f"- Proton 側の指定: {line_link(rev, path, line)}。")
        if p in skips:
            path, line = skips[p]
            output.append(f"- Proton 側の明示除外: {line_link(rev, path, line)}。")
        if matches:
            w = wine["wine_commit"]
            for x in matches:
                other, line = x["path"], x["series_line"]
                if line:
                    detail = f"[series.conf:{line}]({gh('FurDra64/wine', w, 'patches/series.conf', line)}) で指定"
                elif P(other).parent.parent != ROOT:
                    detail = "適用対象の直下 glob には含まれない"
                else:
                    detail = "所属ディレクトリは series.conf の有効行に登録なし"
                output.append(f"- Wine ピンに同一 blob: [{code(other)}]({gh('FurDra64/wine', w, other)})（{detail}）。")
            if p in refs and wine_active:
                output.append("- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。")
        elif p not in refs:
            output.append("- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。")
        if ports is not None:
            if ports:
                output += ["", "### Wine 移植元の記載（直接適用とは独立）"]
                for route in ports:
                    w = wine["wine_commit"]
                    d = route["definition"]
                    scope = "元ファイルを明記" if route["provenance_scope"] == "file" else "元ディレクトリを明記（個別ファイルの同等性を示さない）"
                    series = (f"[series.conf:{route['series_line']}]({gh('CaskPort/wine', w, 'patches/series.conf', route['series_line'])}) で指定" if route["series_line"] else "有効系列への指定なし")
                    output.append(f"- [{code(d)}]({gh('CaskPort/wine', w, d, route['definition_line'])})（{scope}、blob {code(route['definition_blob'])}、{series}）。")
                    if route["target_match"] == "directory_only":
                        output.append("  - 個別の移植先は特定できない。")
                    for target in route["targets"]:
                        output.append(f"  - {'同名の候補' if route['target_match'] == 'same_basename_candidate' else '系列内の移植先'}: [{code(target['path'])}]({gh('CaskPort/wine', w, target['path'])})、blob {code(target['blob'])}。")
                    comparison = route["comparison"]
                    if comparison["status"] != "not_comparable":
                        before, after = comparison["source"], comparison["destination"]
                        result = "一致" if comparison["status"] == "identical_signed_edits" else "不一致"
                        output.append(f"  - 順序付き変更パス・追加削除行の静的照合: {result}（hunk {before['hunks']}→{after['hunks']}、変更行 {before['edits']}→{after['edits']}）。")
                    else:
                        output.append("  - テキスト差分の比較は未確認。")
                    output.append("  - 機能同等性、適用、ビルド、実行結果は未検証。")
            else:
                output.append("- 固定 Wine の definition からも移植先の由来を特定できない。")
        if p in aux and p not in refs:
            for path, line in aux[p]:
                output.append(f"- 補助経路で参照: {line_link(rev, path, line)}。標準適用の証拠ではない。")
        extra = NOTES.get(str(p.relative_to(ROOT)))
        if extra:
            output.append("- 注記: " + extra)
        if p.parent == P("patches/wine-hotfixes/bluetooth-le") and caveats.get("bluetooth"):
            output.append(f"- ドライバーは既定で無効。前処理の指定と起動時の有効化は別。{line_link(rev, PREP, caveats['bluetooth'])}。")
        output += ["", "## 差分の範囲", "", f"- 対象ファイル: {len(files)} 件。テキストの変更ブロック（hunk）: {hunks} 件。"]
        output += [f"  - {code(f)}" for f in files]
        output += ["", "## 検証範囲", "",
                   "このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。"]
        pages[a] = "\n".join(output) + "\n"
    for d in sorted(dirs):
        here = doc(d)
        is_root = d == ROOT
        dd = d.relative_to(ROOT).as_posix()
        below = [p for p in rows if d in p.parents]
        direct = [p for p in below if p.parent == d]
        children = sorted(x for x in dirs if x != d and x.parent == d)
        category = Counter(rows[p][0] for p in below)
        directory_purpose = DIR_PURPOSE.get(dd, "このディレクトリの目的は未確認。各パッチの説明と適用根拠を参照。")
        title = "Proton パッチ台帳" if is_root else f"{d} のパッチ"
        output = [MARK, f"# {title}", ""]
        if is_root:
            output += [f"- 基準: [CaskPort/proton-ge-custom のソース]({gh('CaskPort/proton-ge-custom', rev, ROOT, tree=True)})（{code(rev)}）",
                       f"- Wine サブモジュール: {code(wine['wine_commit'])}。別リポジトリの .patch はこの台帳の件数に含めない。",
                       f"- 検索用データ: [catalog.json](catalog.json)。カテゴリ・タグは所属と変更パスによる分類。ヘッダーの日付は記録値で、公開日や動作確認日ではない。",
                       f"- 対象: Git が追跡する通常ファイルの .patch {len(patches)} 件、patches/ 自体を含むディレクトリ {len(dirs)} 件（配下 {len(dirs)-1} 件）。",
                       "- 未追跡ファイル、シンボリックリンク、サブモジュール内部、patches/ 外は対象外。",
                       "", "## 適用状況の読み方", "",
                       "設定を読み取った結果であり、適用・ビルド・配布・動作を実行して確かめた結果ではない。"
                       "「標準経路での指定を確認できず」は削除推奨や上流未対応を意味しない。"
                       "Wine ピンの patches/ 配下の全追跡通常 .patch と Git blob を照合する。改変版や機能上同等の変更は断定しない。",
                       "", (f"Wine ピンの系列は {line_link(rev, PREP, caveats['wine'])} で先に指定される。" if "wine" in caveats else "")
                       + (f"基準 CI は {line_link(rev, CI, caveats['ci'])} で準備コマンドの失敗をマスクするため、ジョブの緑だけでは個別適用の証明にならない。" if "ci" in caveats else ""),
                       "", "下の件数は主ラベルで集計。明示除外と Wine ピンでの指定は同時に成立し得るため、その場合は Wine ピンを主ラベルにして両方を個別ページに記載する。",
                       "", "## 適用経路の内訳", ""]
        else:
            output += [link("親ディレクトリ", "../README.md") + " · " +
                       link("パッチ台帳", rel(here, P("docs/patches/README.md"))), "",
                       f"基準版の [ソースディレクトリ]({gh('CaskPort/proton-ge-custom', rev, d, tree=True)})。",
                       "", "## 目的と適用順", "", directory_purpose, "",
                       "個別指定と glob の実際の順序はリンク先のスクリプトに従う。"
                       "下表の並びはソースパス順で、ビルド時の順序を保証しない。"
                       "適用・ビルド・ランタイムは再検証していない。", "", "## 適用経路の内訳", ""]
        output += [f"- 直下: {len(direct)} 件、子ディレクトリを含む: {len(below)} 件。"]
        output += [f"- {status}: {count} 件" for status, count in sorted(category.items())]
        inspected = [p for p in below if p in port_rows]
        if inspected:
            file_claim = sum(any(x["provenance_scope"] == "file" for x in port_rows[p]) for p in inspected)
            dir_claim = sum(bool(port_rows[p]) and not any(x["provenance_scope"] == "file" for x in port_rows[p]) for p in inspected)
            output += [f"- 主ラベル経路不明 {len(inspected)} 件の独立調査: 元ファイル記載 {file_claim}、元ディレクトリ記載 {dir_claim}、記載なし {len(inspected)-file_claim-dir_claim}。主ラベルの集計を変更しない。"]
            comparisons = [route["comparison"]["status"] for p in inspected for route in port_rows[p]]
            if comparisons:
                output.append(f"- 移植候補の比較（経路単位）: 追加削除行一致 {comparisons.count('identical_signed_edits')}、異なる {comparisons.count('different_signed_edits')}、比較不可 {comparisons.count('not_comparable')}。")
            if is_root:
                output.append("  ディレクトリ記載＋同名は個別移植の候補であり、追加削除行一致も機能同等性・適用・ビルド・実行の証明ではない。経路不明以外はこの追加判定の対象外（catalog.json の wine_port_routes は null）。")
        if children:
            output += ["", "## 子ディレクトリ", ""]
            output += [f"- {link(code(x.name + '/'), x.name + '/README.md')}（配下 {sum(x in p.parents for p in rows)} パッチ）" for x in children]
        output += ["", "## 直下のパッチ", ""]
        if direct:
            output += ["| パッチ | 設定上の適用経路 | ファイル | hunk |", "| --- | --- | ---: | ---: |"]
            output += [f"| {link(code(p.name), out_for(p).name)} | {rows[p][0]} | {rows[p][1]} | {rows[p][2]} |" for p in direct]
        else:
            output.append("直下に追跡対象の .patch はない。")
        if is_root:
            output += ["", "## 再生成・検査", "", "パッチと適用スクリプトの変更を含むソースのコミットを基準にする。"
                       "ドキュメントだけの変更で基準を前進させる必要はない。作業ツリーではなく、指定したコミットに追跡された内容を読む。",
                       "", "```sh",
                       f"python3 -B docs/patches/generate_catalog.py --baseline {rev}",
                       f"python3 -B docs/patches/generate_catalog.py --baseline {rev} --check --check-current-source HEAD",
                       "python3 -B docs/patches/test_generate_catalog.py",
                       "```", "",
                       "ソースを解析するだけで、準備スクリプトの実行・パッチ適用・ビルド・ネットワークアクセスは行わない。"
                       "同じ Wine ピンでは保存済みの全件目録を再利用する。ピンを更新した場合や旧形式の場合は、固定 Wine コミットを持つリポジトリを "
                       "`--wine-repo <path>` に指定して照合根拠も更新する。"]
        pages[here / "README.md"] = "\n".join(output) + "\n"
    catalog = {"schema": 2, "baseline": rev, "wine_pin": wine["wine_commit"],
               "directories": [str(d) for d in sorted(dirs)], "patches": metadata}
    return pages, json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", len(patches), len(dirs)

def wine_pin(repo, rev):
    for mode, kind, sha, path in tree(repo, rev, "wine"):
        if mode == "160000" and kind == "commit" and path == P("wine"):
            return sha
    raise ValueError("Proton baseline has no Wine submodule pin")


def validated_inventory(evidence, pin):
    if evidence.get("wine_commit") != pin:
        raise ValueError("Wine evidence does not match the pinned Wine submodule commit; refresh using --wine-repo")
    if evidence.get("schema") != EVIDENCE_SCHEMA:
        raise ValueError("Wine evidence is not a complete inventory; refresh using --wine-repo")
    inventory = evidence.get("patch_inventory")
    if not isinstance(inventory, dict):
        raise ValueError("Wine evidence has no patch inventory; refresh using --wine-repo")
    paths = set()
    for sha, records in inventory.items():
        if not re.fullmatch(r"[0-9a-f]{40}", sha) or not isinstance(records, list) or not records:
            raise ValueError("Wine evidence has an invalid blob record; refresh using --wine-repo")
        for record in records:
            path = P(record["path"])
            line = record["series_line"]
            if ROOT not in path.parents or ".." in path.parts or path.suffix != ".patch" or path in paths:
                raise ValueError("Wine evidence has an invalid or duplicate patch path; refresh using --wine-repo")
            if line is not None and (type(line) is not int or line < 1 or path.parent.parent != ROOT):
                raise ValueError("Wine evidence has an invalid series line; refresh using --wine-repo")
            paths.add(path)
    if len(paths) != evidence.get("wine_patch_count"):
        raise ValueError("Wine evidence patch count does not match its inventory; refresh using --wine-repo")
    return inventory


def refresh_evidence(repo, rev, wine_repo):
    pin = wine_pin(repo, rev)
    wine_blobs = {p: sha for mode, kind, sha, p in tree(wine_repo, pin) if mode in ("100644", "100755")}
    script_blob = cmd(wine_repo, "rev-parse", f"{pin}:scripts/apply-patches.sh").decode().strip()
    manifest = text(wine_repo, pin, "patches/series.conf")
    order = {s.split("#", 1)[0].strip(): n for n, s in enumerate(manifest, 1) if s.split("#", 1)[0].strip()}
    evidence = {"schema": EVIDENCE_SCHEMA, "wine_commit": pin,
                "series_blob": wine_blobs[P("patches/series.conf")], "apply_blob": script_blob,
                "wine_patch_count": 0, "patch_inventory": {}}
    for p, sha in sorted(wine_blobs.items()):
        if p.suffix != ".patch":
            continue
        line = order.get(p.parent.name) if p.parent.parent == ROOT else None
        if line and p.parent / "definition" not in wine_blobs:
            raise ValueError(f"Wine series directory missing definition: {p.parent}")
        evidence["patch_inventory"].setdefault(sha, []).append({"path": str(p), "series_line": line})
        evidence["wine_patch_count"] += 1
    evidence["port_definitions"] = port_evidence.build_port_evidence(wine_blobs, order, lambda p: show(wine_repo, pin, p))
    return evidence

def catalog_source_scope(repo, rev):
    # All files in patches, standalone route references, and the Wine gitlink.
    # Keep mode and object identity, not merely path names or worktree bytes.
    # .gitmodules is included because changing the pin source changes provenance.
    raw = cmd(repo, "ls-tree", "-r", "-z", rev, "--", "patches",
              MAKE, CI, "scripts/pp-check.sh", "wine", ".gitmodules")
    records = {}
    for record in raw.split(b"\0"):
        if not record:
            continue
        identity, path = record.split(b"\t", 1)
        if path in records:
            raise ValueError("duplicate path in catalog source tree")
        records[path] = identity
    return records


def require_current_source(repo, baseline, current):
    old = catalog_source_scope(repo, baseline)
    new = catalog_source_scope(repo, current)
    changed = sorted(p for p in set(old) | set(new) if old.get(p) != new.get(p))
    if changed:
        sample = ", ".join(repr(p.decode("utf-8", "surrogateescape")) for p in changed[:8])
        raise ValueError(f"catalog source scope differs in {len(changed)} tracked paths: {sample}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True, help="Git ref containing the tracked patch sources")
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--out", type=Path, help="output repo root, defaults to --repo")
    parser.add_argument("--wine-repo", type=Path, help="local Wine repo supplying the exact submodule commit")
    parser.add_argument("--check", action="store_true", help="compare only; do not write any files")
    parser.add_argument("--check-current-source", metavar="REF",
                        help="also require the current ref to match the documented source scope")

    args = parser.parse_args()
    out = args.out or args.repo
    rev = cmd(args.repo, "rev-parse", "--verify", f"{args.baseline}^{{commit}}").decode().strip()
    if args.check_current_source:
        if not args.check:
            parser.error("--check-current-source requires --check")
        current = cmd(args.repo, "rev-parse", "--verify",
                      f"{args.check_current_source}^{{commit}}").decode().strip()
        try:
            require_current_source(args.repo, rev, current)
        except ValueError as exc:
            parser.exit(1, f"{exc}\n")
    fixture = out / "docs/patches/wine-pin-evidence.json"
    if args.wine_repo:
        wine = refresh_evidence(args.repo, rev, args.wine_repo)
    else:
        wine = json.loads(fixture.read_text())
    try:
        pages, catalog_json, patch_count, dir_count = render(args.repo, rev, wine)
    except (KeyError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    catalog_path = out / "docs/patches/catalog.json"
    stale = []
    for old in (out / "docs/patches").rglob("*.md"):
        if P(old.relative_to(out).as_posix()) not in pages and old.read_text().startswith(MARK):
            stale.append(old)
    if args.check:
        mismatch = [p for p, body in pages.items() if not (out / p).exists() or (out / p).read_text() != body]
        mismatch += stale
        if not catalog_path.exists() or catalog_path.read_text() != catalog_json:
            mismatch.append(catalog_path)
        if args.wine_repo and (not fixture.exists() or json.loads(fixture.read_text()) != wine):
            mismatch.append(fixture)
        if mismatch:
            parser.exit(1, f"{len(mismatch)} missing/changed/stale catalog entries; first: {mismatch[:5]}\n")
    else:
        for p, body in pages.items():
            f = out / p
            f.parent.mkdir(parents=True, exist_ok=True)
            if f.exists() and not f.read_text().startswith(MARK):
                raise ValueError(f"refusing to replace handwritten documentation: {f}")
            f.write_text(body)
        for f in stale:
            f.unlink()
        catalog_path.write_text(catalog_json)
        if args.wine_repo:
            fixture.write_text(json.dumps(wine, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    print(f"{patch_count} patch pages; {dir_count} directory pages; {len(pages)} Markdown files; baseline {rev}")

if __name__ == "__main__":
    main()
