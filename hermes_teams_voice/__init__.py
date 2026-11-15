"""Microsoft Teams voice/CVI plugin for Hermes Agent / Plugin giọng nói-video Microsoft Teams cho Hermes Agent.

EN
--
``hermes-plugin-teams-voice`` is the pip-distributable packaging of the
``teams_voice`` plugin for Hermes Agent (https://hermes-agent.nousresearch.com).
It hosts the HMAC-authenticated WebSocket bridge that a media worker dials into
and drives the live Microsoft Teams call: realtime (OpenAI/Azure
speech-to-speech) or streaming (STT -> agent -> TTS), camera/screen vision,
avatar driver cues, group-call etiquette, DTMF, bilingual EN/AR, meeting
recap/minutes, and SharePoint (OneDrive) file send. Full capabilities and
configuration are described in the README.

This public distribution ships a clean, documented skeleton only: the package
builds, installs and imports so the entry-point machinery works end to end.
The full media bridge ships in the private build (see the README for the
capability list).

VI
--
``hermes-plugin-teams-voice`` là bản đóng gói pip của plugin ``teams_voice``
cho Hermes Agent (https://hermes-agent.nousresearch.com). Nó chủ trì cầu
WebSocket xác thực HMAC mà media worker kết nối vào và điều khiển cuộc gọi
Microsoft Teams trực tiếp: realtime (speech-to-speech OpenAI/Azure) hoặc
streaming (STT -> agent -> TTS), tầm nhìn camera/màn hình, tín hiệu điều khiển
avatar, nghi thức gọi nhóm, DTMF, song ngữ EN/AR, recap/biên bản cuộc họp và
gửi tệp qua SharePoint (OneDrive). Toàn bộ khả năng và cấu hình mô tả trong
README.

Bản phát hành công khai này chỉ là khung xương gọn gàng, có tài liệu: gói dựng,
cài đặt và import được để cơ chế entry-point hoạt động trọn vẹn. Cầu media đầy
đủ nằm trong bản dựng riêng (xem README để biết danh sách khả năng).
"""

import logging

__all__ = ["register"]

logger = logging.getLogger(__name__)


def register(ctx):
    """Hermes entry point: register the ``teams-voice`` plugin / Điểm vào của Hermes: đăng ký plugin ``teams-voice``.

    EN: Documented no-op stub of the public skeleton. It registers nothing and
    raises nothing; it only logs a warning that the full Teams media bridge
    ships in the private build (capabilities are listed in the README). The
    argument ``ctx`` is the Hermes plugin context that the full build uses to
    register the ``teams-voice`` CLI, the status tool and the session hook.

    VI: No-op có tài liệu của khung xương công khai. Hàm không đăng ký gì và
    không ném lỗi; chỉ ghi log cảnh báo rằng cầu media Teams đầy đủ nằm trong
    bản dựng riêng (danh sách khả năng xem trong README). Tham số ``ctx`` là
    ngữ cảnh plugin của Hermes mà bản đầy đủ dùng để đăng ký CLI
    ``teams-voice``, công cụ trạng thái và session hook.
    """
    logger.warning(
        "hermes_teams_voice: public skeleton only — the full Teams media bridge "
        "ships in the private build; see the README for capabilities. "
        "/ Chỉ là khung xương công khai — cầu media Teams đầy đủ nằm trong bản "
        "dựng riêng; xem README để biết khả năng."
    )
