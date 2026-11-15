<div align="center">

# hermes-plugin-teams-voice

**Plugin Hermes cho cuộc gọi thoại/video Microsoft Teams (Conversational Video Interface)**

**Hermes plugin for Microsoft Teams voice/video (Conversational Video Interface)**

[![PyPI](https://img.shields.io/pypi/v/hermes-plugin-teams-voice.svg)](https://pypi.org/project/hermes-plugin-teams-voice/)
[![Python](https://img.shields.io/pypi/pyversions/hermes-plugin-teams-voice.svg)](https://pypi.org/project/hermes-plugin-teams-voice/)
[![CI](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Tiếng Việt** | **English**

[GitHub](https://github.com/hitechcloudvn/hermes-plugin-teams-voice) · [GitLab](https://gitlab.com/hitechcloudvn/hermes-plugin-teams-voice)

</div>

---

## 🇻🇳 Tiếng Việt

### Giới thiệu

`hermes-plugin-teams-voice` là [plugin cho Hermes Agent](https://hermes-agent.nousresearch.com) thêm **giọng nói/video Microsoft Teams (Conversational Video Interface)**, được đóng gói thành plugin standalone cài được bằng pip: cài *trên* một bản Hermes bình thường, không cần fork.

Plugin (tên **`teams_voice`**) chủ trì cầu WebSocket xác thực HMAC mà media worker kết nối vào, và điều khiển cuộc gọi: realtime (speech-to-speech OpenAI/Azure) **hoặc** streaming (STT→agent→TTS), tầm nhìn camera/màn hình, tín hiệu điều khiển avatar (expression / visemes / show-to-caller), nghi thức gọi nhóm, DTMF, song ngữ EN/AR, recap/biên bản cuộc họp, và gửi tệp qua SharePoint (OneDrive).

### Tính năng

- **Cầu WebSocket xác thực HMAC** — media worker quay số vào `ws://host:port/voice/msteams/stream`; `shared_secret` phải khớp từng byte
- **Hai chế độ đàm thoại** — realtime (speech-to-speech) hoặc streaming (STT→agent→TTS)
- **Tầm nhìn camera/màn hình** — mô hình nhìn thấy nội dung người gọi chia sẻ
- **Tín hiệu điều khiển avatar** — expression / visemes / show-to-caller
- **Nghi thức gọi nhóm** — etiquette cho group call, DTMF
- **Song ngữ EN/AR**
- **Recap/biên bản cuộc họp** — đăng biên bản khi kết thúc cuộc gọi
- **Gửi tệp SharePoint (OneDrive)** — đính kèm tệp/biên bản vào chat
- **Cài không cần fork** — pip-installable, cài đè lên Hermes bình thường

### Cài đặt

Cài vào **cùng môi trường Python với Hermes**: Hermes phát hiện plugin qua entry-point `hermes_agent.plugins` và import nó trong cùng tiến trình.

Trước tiên, tìm venv của Hermes (trình cài đặt để nó dưới `~/.hermes/.../venv`):

```bash
find ~ -path "*/.hermes/*/venv" -type d 2>/dev/null
```

Sau đó cài vào venv đó, nhắm vào trình thông dịch của nó (Linux/macOS `<venv>/bin/python`, Windows `<venv>\Scripts\python.exe`), hoặc kích hoạt venv trước và bỏ `--python`.

**A. từ PyPI (khuyến nghị):**

```bash
uv pip install --python /path/to/hermes/venv/bin/python hermes-plugin-teams-voice
# hoặc, khi đã kích hoạt venv Hermes:  pip install hermes-plugin-teams-voice
```

**B. từ GitHub (mới nhất / pre-release):**

```bash
uv pip install --python /path/to/hermes/venv/bin/python \
  "git+https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git"
```

**C. từ bản sao cục bộ (phát triển):**

```bash
git clone https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git
uv pip install --python /path/to/hermes/venv/bin/python -e ./hermes-plugin-teams-voice
```

> Cài vào nhầm môi trường nghĩa là Hermes sẽ không thấy plugin.
> Âm thanh mượt hơn (tuỳ chọn): thêm extra `numpy`, ví dụ `hermes-plugin-teams-voice[numpy]`.

### Sử dụng

#### Bật plugin + chạy

Các plugin entry-point là **opt-in**: thêm `teams_voice` vào `plugins.enabled` trong **`~/.hermes/config.yaml`** (xem [Cấu hình](#cấu-hình) bên dưới). `hermes plugins enable` **không** hoạt động với plugin cài bằng pip (nó chỉ thấy plugin bundled/user-dir), vì vậy hãy bật trong config:

```yaml
plugins:
  enabled:
    - teams_voice
```

Sau đó chạy:

```bash
hermes teams-voice serve --handler realtime    # voice bridge; còn có: streaming | echo | logging
hermes gateway run                             # (riêng biệt) mặt phẳng chat Teams + cron
```

#### Cấu hình

Cấu hình nằm trong các file của chính Hermes (gói này không kèm file nào). Thiết lập không bí mật nằm trong **`config.yaml`**; bí mật nằm trong **`.env`** và được tham chiếu bằng `${VAR}`.

**`~/.hermes/config.yaml`**, dưới `plugins.entries.teams_voice.config`:

```yaml
plugins:
  enabled:
    - teams_voice                          # entry-point plugins are opt-in
  entries:
    teams_voice:
      config:
        shared_secret: ${TEAMS_VOICE_SHARED_SECRET}   # MUST byte-match the worker's secret
        host: 127.0.0.1
        port: 8443                         # voice WS the worker dials: ws://host:port/voice/msteams/stream
        share_point_site_id: ${TEAMS_SHAREPOINT_SITE_ID}  # optional: attach files/minutes to the chat
        meeting_recap: true                # optional: post minutes at call end
        allowlist: []                      # optional: caller AAD object ids (empty = allow all)
        session_scope: per-call            # per-call | per-thread | per-aad
        # Realtime (speech-to-speech) brain - Azure OpenAI Realtime:
        realtime:
          backend: azure                   # azure | openai
          azure_endpoint: https://<your-azure-resource>.cognitiveservices.azure.com
          azure_deployment: gpt-realtime
          azure_api_version: 2025-04-01-preview
          voice: cedar
          api_key: ${AZURE_FOUNDRY_API_KEY}
          vad_threshold: 0.5
          prefix_padding_ms: 300
          silence_duration_ms: 500
```

> **OpenAI công khai** thay cho Azure: đặt `backend: openai`, `model: gpt-realtime`,
> `api_key: ${OPENAI_API_KEY}`, và bỏ các khoá `azure_*`.
> **Streaming** (STT→agent→TTS) thay cho realtime: bỏ khối `realtime:` và chạy
> `hermes teams-voice serve --handler streaming` (cần `ffmpeg` trên PATH).

**`~/.hermes/.env`**, các bí mật được tham chiếu ở trên (cộng thêm credential mặt phẳng chat Teams nếu bạn cũng chạy `hermes gateway run`):

```bash
# Voice bridge
TEAMS_VOICE_SHARED_SECRET=<same value as the media worker's shared secret>
AZURE_FOUNDRY_API_KEY=<azure-openai-key>                 # or OPENAI_API_KEY for public OpenAI
TEAMS_SHAREPOINT_SITE_ID=<host>,<siteGuid>,<webGuid>     # optional (needs Graph Sites.ReadWrite.All)

# Teams chat plane (platforms/teams) - only if you run the gateway:
TEAMS_CLIENT_ID=<bot-app-id>
TEAMS_CLIENT_SECRET=<bot-app-secret>
TEAMS_TENANT_ID=<azure-ad-tenant-id>
```

`shared_secret` **phải khớp từng byte** với shared secret của media worker, nếu không bắt tay HMAC sẽ thất bại. Tham chiếu khoá đầy đủ (mọi tuỳ chọn, chế độ streaming, DLP/audit, các quyền Microsoft Graph bắt buộc): [`hermes_teams_voice/README.md`](hermes_teams_voice/README.md).

#### Nâng cấp / gỡ cài đặt

```bash
uv pip install --upgrade hermes-plugin-teams-voice
uv pip uninstall hermes-plugin-teams-voice     # sau đó nó biến mất khỏi `hermes plugins list`
```

#### Cách plugin được nạp

Hermes phát hiện plugin pip qua nhóm entry-point `hermes_agent.plugins`. Gói này khai báo:

```toml
[project.entry-points."hermes_agent.plugins"]
teams_voice = "hermes_teams_voice"
```

Hermes import `hermes_teams_voice` và gọi `register(ctx)` của nó, đăng ký CLI `teams-voice`, công cụ trạng thái và session hook. Các plugin entry-point là opt-in, vì vậy `teams_voice` phải nằm trong `plugins.enabled` (thêm trong `config.yaml`; `hermes plugins enable` không thấy plugin cài bằng pip).

#### Quan hệ với plugin bundled

Đây là cùng mã nguồn với plugin in-tree `plugins/teams_voice`, được đóng gói lại để phân phối qua pip để bạn không phải fork Hermes. Cài trên Hermes **nguyên bản**; đừng giữ đồng thời một `teams_voice` bundled (trùng tên → entry-point sẽ che nó).

- **Voice/CVI** hoạt động đầy đủ trên Hermes nguyên bản.
- **Chat-plane governance + đính kèm tệp SharePoint** phụ thuộc adapter nâng cao `plugins/platforms/teams`; thiếu nó plugin **vẫn chạy, chỉ suy giảm** (ví dụ: biên bản cuộc họp đăng dạng text thay vì thẻ tệp SharePoint).

### Yêu cầu

- Một bản **Hermes Agent** đang chạy (runtime chủ; không phải gói PyPI).
- Python ≥ 3.10 và `aiohttp`; `ffmpeg` trên PATH cho giải mã TTS ở chế độ streaming.
- Một media worker nối âm thanh/video cuộc gọi Teams trực tiếp vào plugin qua WebSocket HMAC (mã nguồn mở, repo riêng).

### Giấy phép

MIT — xem [LICENSE](LICENSE). © 2026 HiTechCloud.VN. Bảo trì bởi **[HiTechCloud.VN](https://hitechcloud.vn)**.

---

## 🇬🇧 English

### Overview

`hermes-plugin-teams-voice` adds Microsoft Teams **voice/video (Conversational Video Interface)** to [Hermes Agent](https://hermes-agent.nousresearch.com), packaged as a standalone, pip-installable plugin: install it *on top of* a normal Hermes install, no fork required.

The plugin (name **`teams_voice`**) hosts the HMAC-authenticated WebSocket bridge that a media worker dials into, and drives the call: realtime (OpenAI/Azure speech-to-speech) **or** streaming (STT→agent→TTS), camera/screen vision, the avatar driver cues (expression / visemes / show-to-caller), group-call etiquette, DTMF, bilingual EN/AR, meeting recap/minutes, and SharePoint (OneDrive) file send.

### Features

- **HMAC-authenticated WebSocket bridge** — the media worker dials into `ws://host:port/voice/msteams/stream`; `shared_secret` must byte-match
- **Two conversational modes** — realtime (speech-to-speech) or streaming (STT→agent→TTS)
- **Camera/screen vision** — the model sees what the caller shares
- **Avatar driver cues** — expression / visemes / show-to-caller
- **Group-call etiquette** — group-call etiquette, DTMF
- **Bilingual EN/AR**
- **Meeting recap/minutes** — posts minutes at call end
- **SharePoint (OneDrive) file send** — attaches files/minutes to the chat
- **No fork required** — pip-installable on top of vanilla Hermes

### Installation

Install into the **same Python environment as Hermes**: it discovers the plugin via the `hermes_agent.plugins` entry-point and imports it in-process.

First locate the Hermes venv (the installer puts it under `~/.hermes/.../venv`):

```bash
find ~ -path "*/.hermes/*/venv" -type d 2>/dev/null
```

Then install into that venv, targeting its interpreter (Linux/macOS `<venv>/bin/python`, Windows `<venv>\Scripts\python.exe`), or activate the venv first and drop `--python`.

**A. from PyPI (recommended):**

```bash
uv pip install --python /path/to/hermes/venv/bin/python hermes-plugin-teams-voice
# or, with the Hermes venv activated:  pip install hermes-plugin-teams-voice
```

**B. from GitHub (latest / pre-release):**

```bash
uv pip install --python /path/to/hermes/venv/bin/python \
  "git+https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git"
```

**C. from a local checkout (development):**

```bash
git clone https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git
uv pip install --python /path/to/hermes/venv/bin/python -e ./hermes-plugin-teams-voice
```

> Installing into the wrong environment means Hermes won't see the plugin.
> Faster audio (optional): add the `numpy` extra, e.g. `hermes-plugin-teams-voice[numpy]`.

### Usage

#### Enable + run

Entry-point plugins are **opt-in**: add `teams_voice` to `plugins.enabled` in **`~/.hermes/config.yaml`** (see [Configuration](#configuration) below). `hermes plugins enable` does **not** work for pip-installed plugins (it only sees bundled/user-dir plugins), so enable it in config:

```yaml
plugins:
  enabled:
    - teams_voice
```

Then run:

```bash
hermes teams-voice serve --handler realtime    # voice bridge; also: streaming | echo | logging
hermes gateway run                             # (separately) the Teams chat plane + cron
```

#### Configuration

Config lives in Hermes's own files (this package ships none). Non-secret settings go in **`config.yaml`**; secrets go in **`.env`** and are referenced with `${VAR}`.

**`~/.hermes/config.yaml`**, under `plugins.entries.teams_voice.config`:

```yaml
plugins:
  enabled:
    - teams_voice                          # entry-point plugins are opt-in
  entries:
    teams_voice:
      config:
        shared_secret: ${TEAMS_VOICE_SHARED_SECRET}   # MUST byte-match the worker's secret
        host: 127.0.0.1
        port: 8443                         # voice WS the worker dials: ws://host:port/voice/msteams/stream
        share_point_site_id: ${TEAMS_SHAREPOINT_SITE_ID}  # optional: attach files/minutes to the chat
        meeting_recap: true                # optional: post minutes at call end
        allowlist: []                      # optional: caller AAD object ids (empty = allow all)
        session_scope: per-call            # per-call | per-thread | per-aad
        # Realtime (speech-to-speech) brain - Azure OpenAI Realtime:
        realtime:
          backend: azure                   # azure | openai
          azure_endpoint: https://<your-azure-resource>.cognitiveservices.azure.com
          azure_deployment: gpt-realtime
          azure_api_version: 2025-04-01-preview
          voice: cedar
          api_key: ${AZURE_FOUNDRY_API_KEY}
          vad_threshold: 0.5
          prefix_padding_ms: 300
          silence_duration_ms: 500
```

> **Public OpenAI** instead of Azure: set `backend: openai`, `model: gpt-realtime`,
> `api_key: ${OPENAI_API_KEY}`, and drop the `azure_*` keys.
> **Streaming** (STT→agent→TTS) instead of realtime: omit the `realtime:` block and run
> `hermes teams-voice serve --handler streaming` (needs `ffmpeg` on PATH).

**`~/.hermes/.env`**, the secrets referenced above (plus Teams chat-plane creds if you also run `hermes gateway run`):

```bash
# Voice bridge
TEAMS_VOICE_SHARED_SECRET=<same value as the media worker's shared secret>
AZURE_FOUNDRY_API_KEY=<azure-openai-key>                 # or OPENAI_API_KEY for public OpenAI
TEAMS_SHAREPOINT_SITE_ID=<host>,<siteGuid>,<webGuid>     # optional (needs Graph Sites.ReadWrite.All)

# Teams chat plane (platforms/teams) - only if you run the gateway:
TEAMS_CLIENT_ID=<bot-app-id>
TEAMS_CLIENT_SECRET=<bot-app-secret>
TEAMS_TENANT_ID=<azure-ad-tenant-id>
```

`shared_secret` **must byte-match** the media worker's shared secret or the HMAC handshake fails. Full key reference (every option, streaming mode, DLP/audit, the required Microsoft Graph permissions): [`hermes_teams_voice/README.md`](hermes_teams_voice/README.md).

#### Upgrade / uninstall

```bash
uv pip install --upgrade hermes-plugin-teams-voice
uv pip uninstall hermes-plugin-teams-voice     # then it disappears from `hermes plugins list`
```

#### How it loads

Hermes discovers pip plugins via the `hermes_agent.plugins` entry-point group. This package exposes:

```toml
[project.entry-points."hermes_agent.plugins"]
teams_voice = "hermes_teams_voice"
```

Hermes imports `hermes_teams_voice` and calls its `register(ctx)`, registering the `teams-voice` CLI, the status tool, and the session hook. Entry-point plugins are opt-in, so `teams_voice` must be in `plugins.enabled` (add it in `config.yaml`; `hermes plugins enable` does not see pip-installed plugins).

#### Relationship to the bundled plugin

This is the same code as the in-tree `plugins/teams_voice` plugin, repackaged for pip distribution so you don't have to fork Hermes. Install it on **vanilla** Hermes; don't also keep a bundled `teams_voice` (same name → the entry-point would shadow it).

- **Voice/CVI** works fully on vanilla Hermes.
- **Chat-plane governance + SharePoint file attach** depend on the enhanced `plugins/platforms/teams` adapter; without it the plugin **degrades gracefully** (e.g. meeting minutes post as text instead of a SharePoint file card).

### Requirements

- A working **Hermes Agent** install (the host; not a PyPI package).
- Python ≥ 3.10 and `aiohttp`; `ffmpeg` on PATH for streaming-mode TTS decode.
- A media worker that bridges the live Teams call audio/video into this plugin over the HMAC WebSocket (open-source, separate repo).

### License

MIT — see [LICENSE](LICENSE). © 2026 HiTechCloud.VN. Maintained by **[HiTechCloud.VN](https://hitechcloud.vn)**.
