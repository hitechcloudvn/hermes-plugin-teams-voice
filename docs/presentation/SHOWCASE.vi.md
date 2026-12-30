<p align="center"><img src="images/banner-vi.png" alt="Hermes Teams Voice (khung công khai)"></p>

# Showcase: Hermes Teams Voice (khung công khai)

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Khung gói cho plugin giọng nói Microsoft Teams của Hermes Agent.

Tải về: [PowerPoint](hermes-plugin-teams-voice-vi.pptx) · [PDF](hermes-plugin-teams-voice-vi.pdf)

## Làm được gì và không làm được gì

| Trước đây | Với dự án này |
| --- | --- |
| Bạn muốn xem Hermes tìm plugin cài bằng pip thế nào | Một gói entry point tối giản, chạy được |
| Bạn cần chuẩn bị cấu hình trước khi có bản đầy đủ | Các thiết lập của bản đầy đủ được ghi ở đây |
| Bạn nghĩ pip install xong là gọi Teams được | Không: cầu nối media không nằm trong gói này |

## Thực tế trong kho có gì

<img src="images/features-vi.png" alt="Gói cài đặt được; Entry point; Stub nói rõ thực trạng; Cấu hình tham khảo">

## Hermes làm gì với gói này

<img src="images/flow-vi.png" alt="Cài đặt → Bật → Nhận diện → Đăng ký">

## Các tệp trong kho

| Thành phần | Nhiệm vụ |
| --- | --- |
| hermes_teams_voice/__init__.py | Mô tả module và stub register(ctx) |
| pyproject.toml | Thông tin gói, entry point, extra numpy tuỳ chọn |
| .github/workflows/ | Kiểm tra build, xuất bản gói và phát hành |

## Kiểm tra việc đóng gói

1. Cài gói vào môi trường của Hermes
2. Thêm teams_voice vào plugins.enabled rồi khởi động lại Hermes
3. Tìm dòng cảnh báo của bản khung trong log

```bash
# inside the Python environment that runs Hermes
uv pip install --python /path/to/hermes/venv/bin/python \
  -e ./hermes-plugin-teams-voice    # your clone

# ~/.hermes/config.yaml
#   plugins:
#     enabled:
#       - teams_voice
```

## Cần đọc trước

- **Không có cuộc gọi, CLI hay công cụ.** Lệnh hermes teams-voice và cầu WebSocket chỉ có trong bản đầy đủ
- **Media worker là phần riêng.** Bản đầy đủ còn cần một worker tham gia cuộc gọi Teams
- **Chưa có bộ test.** CI chỉ build và kiểm tra gói, không có test chức năng

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hermes-plugin-teams-voice-vi.pdf)
