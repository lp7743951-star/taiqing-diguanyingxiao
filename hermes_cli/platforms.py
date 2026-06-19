"""
Shared platform registry for Hanpass.

Single source of truth for platform metadata consumed by both
skills_config (label display) and tools_config (default toolset
resolution).  Import ``PLATFORMS`` from here instead of maintaining
duplicate dicts in each module.
"""

from collections import OrderedDict
from typing import NamedTuple


class PlatformInfo(NamedTuple):
    """Metadata for a single platform entry."""
    label: str
    default_toolset: str


# Ordered so that TUI menus are deterministic.
PLATFORMS: OrderedDict[str, PlatformInfo] = OrderedDict([
    ("cli",            PlatformInfo(label="馃枼锔? CLI",            default_toolset="hanpass-cli")),
    ("telegram",       PlatformInfo(label="馃摫 Telegram",        default_toolset="hanpass-telegram")),
    ("discord",        PlatformInfo(label="馃挰 Discord",         default_toolset="hanpass-discord")),
    ("slack",          PlatformInfo(label="馃捈 Slack",           default_toolset="hanpass-slack")),
    ("whatsapp",       PlatformInfo(label="馃摫 WhatsApp",        default_toolset="hanpass-whatsapp")),
    ("whatsapp_cloud", PlatformInfo(label="馃摫 WhatsApp Business (Cloud)", default_toolset="hanpass-whatsapp")),
    ("signal",         PlatformInfo(label="馃摗 Signal",          default_toolset="hanpass-signal")),
    ("bluebubbles",    PlatformInfo(label="馃挋 BlueBubbles",     default_toolset="hanpass-bluebubbles")),
    ("email",          PlatformInfo(label="馃摟 Email",           default_toolset="hanpass-email")),
    ("homeassistant",  PlatformInfo(label="馃彔 Home Assistant",  default_toolset="hanpass-homeassistant")),
    ("mattermost",     PlatformInfo(label="馃挰 Mattermost",      default_toolset="hanpass-mattermost")),
    ("matrix",         PlatformInfo(label="馃挰 Matrix",          default_toolset="hanpass-matrix")),
    ("dingtalk",       PlatformInfo(label="馃挰 DingTalk",        default_toolset="hanpass-dingtalk")),
    ("feishu",         PlatformInfo(label="馃 Feishu",          default_toolset="hanpass-feishu")),
    ("wecom",          PlatformInfo(label="馃挰 WeCom",           default_toolset="hanpass-wecom")),
    ("wecom_callback", PlatformInfo(label="馃挰 WeCom Callback",  default_toolset="hanpass-wecom-callback")),
    ("weixin",         PlatformInfo(label="馃挰 Weixin",          default_toolset="hanpass-weixin")),
    ("qqbot",          PlatformInfo(label="馃挰 QQBot",           default_toolset="hanpass-qqbot")),
    ("yuanbao",        PlatformInfo(label="馃 Yuanbao",         default_toolset="hanpass-yuanbao")),
    ("webhook",        PlatformInfo(label="馃敆 Webhook",         default_toolset="hanpass-webhook")),
    ("api_server",     PlatformInfo(label="馃寪 API Server",      default_toolset="hanpass-api-server")),
    ("cron",           PlatformInfo(label="鈴?Cron",            default_toolset="hanpass-cron")),
])


def platform_label(key: str, default: str = "") -> str:
    """Return the display label for a platform key, or *default*.

    Checks the static PLATFORMS dict first, then the plugin platform
    registry for dynamically registered platforms.
    """
    info = PLATFORMS.get(key)
    if info is not None:
        return info.label
    # Check plugin registry
    try:
        from gateway.platform_registry import platform_registry
        entry = platform_registry.get(key)
        if entry:
            return f"{entry.emoji}  {entry.label}" if entry.emoji else entry.label
    except Exception:
        pass
    return default


def get_all_platforms() -> "OrderedDict[str, PlatformInfo]":
    """Return PLATFORMS merged with any plugin-registered platforms.

    Plugin platforms are appended after builtins.  This is the function
    that tools_config and skills_config should use for platform menus.
    """
    merged = OrderedDict(PLATFORMS)
    try:
        from gateway.platform_registry import platform_registry
        for entry in platform_registry.plugin_entries():
            if entry.name not in merged:
                merged[entry.name] = PlatformInfo(
                    label=f"{entry.emoji}  {entry.label}" if entry.emoji else entry.label,
                    default_toolset=f"hanpass-{entry.name}",
                )
    except Exception:
        pass
    return merged
