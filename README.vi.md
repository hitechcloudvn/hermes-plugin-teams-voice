<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="Hermes Teams Voice (khung công khai): Khung gói cho plugin giọng nói Microsoft Teams của Hermes Agent"></p>

# Hermes Teams Voice (khung công khai)

[English](README.md) · **Tiếng Việt**

Kho này chứa **khung công khai** của plugin `teams_voice` cho [Hermes Agent](https://hermes-agent.nousresearch.com). Gói cài được, import được và được Hermes nhận ra, nhưng không xử lý cuộc gọi: `register(ctx)` chỉ ghi một dòng log báo rằng cầu nối media đầy đủ nằm ở bản riêng. Dùng kho để tìm hiểu hoặc thử cách đóng gói plugin, và để xem trước cấu hình của bản đầy đủ.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hermes-plugin-teams-voice-vi.pptx), [PDF](docs/presentation/hermes-plugin-teams-voice-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Thực tế trong kho có gì: Gói cài đặt được; Entry point; Stub nói rõ thực trạng; Cấu hình tham khảo"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Cài đặt → Bật → Nhận diện → Đăng ký"></p>

## Trạng thái

| Phần | Có trong kho này |
|---|---|
| Gói Python, entry point, type marker | Có |
| Lệnh `teams-voice`, công cụ trạng thái, session hook | Không, chỉ ở bản đầy đủ |
| Cầu WebSocket HMAC, chế độ realtime và streaming | Không, chỉ ở bản đầy đủ |
| Media worker tham gia cuộc gọi Teams | Không, là thành phần riêng |

Phần dưới tách rõ những gì chạy được hôm nay và những gì chỉ mô tả cho bản đầy đủ.

## Cài bản khung

Cài vào **đúng môi trường Python của Hermes**. Trình cài đặt thường đặt nó dưới `~/.hermes/.../venv`:

```bash
find ~ -path "*/.hermes/*/venv" -type d 2>/dev/null

uv pip install --python /path/to/hermes/venv/bin/python \
  "git+https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git"
```

Khi phát triển, cài bản sao cục bộ ở chế độ editable:

```bash
git clone https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git
uv pip install --python /path/to/hermes/venv/bin/python -e ./hermes-plugin-teams-voice
```

Plugin cài bằng pip phải bật thủ công và `hermes plugins enable` không nhìn thấy loại này. Bật trong `~/.hermes/config.yaml`:

```yaml
plugins:
  enabled:
    - teams_voice
```

Sau khi khởi động lại, log của Hermes có cảnh báo từ `hermes_teams_voice` rằng chỉ có bản khung công khai. Đó là kết quả đúng.

## Hermes nạp gói thế nào

```toml
[project.entry-points."hermes_agent.plugins"]
teams_voice = "hermes_teams_voice"
```

Hermes import `hermes_teams_voice` rồi gọi `register(ctx)`. Ở bản đầy đủ, hàm này đăng ký lệnh `teams-voice`, một công cụ trạng thái và session hook. Ở đây hàm chỉ ghi log. Đừng giữ thêm plugin khác cùng tên `teams_voice` trong một bản Hermes vì sẽ trùng tên.

## Tham khảo: bản đầy đủ

Phần này mô tả bản riêng. Không mục nào ở đây chạy được với gói công khai.

- Cầu WebSocket xác thực bằng HMAC tại `ws://host:port/voice/msteams/stream` để media worker kết nối vào
- Hai chế độ hội thoại: realtime (giọng nói sang giọng nói, OpenAI hoặc Azure) và streaming (giọng nói ra chữ, agent, chữ ra giọng nói)
- Nhìn camera và màn hình, tín hiệu avatar, ứng xử trong cuộc gọi nhóm, DTMF, tiếng Anh và tiếng Ả Rập
- Biên bản cuộc họp và gửi tệp qua SharePoint

Thiết lập nằm trong tệp của Hermes. Giá trị không bí mật đặt ở `~/.hermes/config.yaml`:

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

Bí mật đặt ở `~/.hermes/.env`:

```bash
TEAMS_VOICE_SHARED_SECRET=<same value as the media worker>
AZURE_FOUNDRY_API_KEY=<azure-openai-key>       # or OPENAI_API_KEY
TEAMS_SHAREPOINT_SITE_ID=<host>,<siteGuid>,<webGuid>   # optional
```

Shared secret phải giống từng byte với shared secret của media worker, nếu không bước bắt tay sẽ thất bại. `allowlist` rỗng nghĩa là nhận mọi người gọi. Với API OpenAI công khai, dùng `backend: openai`, `model: gpt-realtime`, `api_key: ${OPENAI_API_KEY}` và bỏ các khoá `azure_*`.

## Yêu cầu

- Một bản Hermes Agent đang chạy
- Python 3.10 trở lên; `aiohttp` được cài kèm gói
- Extra `numpy` tuỳ chọn, bản đầy đủ dùng để đổi tần số lấy mẫu âm thanh

## Phát triển

CI build wheel và gói nguồn, kiểm tra metadata bằng `twine check --strict` và kiểm tra có tệp giấy phép. Làm tương tự trên máy:

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

## Giấy phép

MIT, xem [LICENSE](LICENSE). © 2026 HiTechCloud.VN. Bảo trì bởi [HiTechCloud.VN](https://hitechcloud.vn).

## Kho mã nguồn

[![CI](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- GitHub: <https://github.com/hitechcloudvn/hermes-plugin-teams-voice>
- GitLab: <https://gitlab.com/hitechcloudvn/hermes-plugin-teams-voice>

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md)
