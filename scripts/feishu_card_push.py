#!/usr/bin/env python3
"""Push clean interactive Feishu cards (welcome pack & daily AI digest) via Webhook.

Reads FEISHU_WEBHOOK_URL from environment variable — never hardcode secrets in repo.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

WIKI_URL = "https://lcngbtflqxpl.feishu.cn/wiki/BP7qwAvjHibm6AkkmkccXKegn7d"
GITHUB_PROFILE_URL = "https://github.com/0xTaoZ"
ONEBRAIN_URL = "https://github.com/0xTaoZ/onebrain-rooms"
RECALL_URL = "https://github.com/0xTaoZ/brain-recall"
DSH_AEGIS_URL = "https://github.com/0xTaoZ/dsh-aegis"


def build_welcome_card() -> dict:
    return {
        "msg_type": "interactive",
        "card": {
            "config": {"wide_screen_mode": True},
            "header": {
                "title": {
                    "tag": "plain_text",
                    "content": "🎁 终于把咱们这个开源 AI 社区开起来了！",
                },
                "template": "blue",
            },
            "elements": [
                {
                    "tag": "markdown",
                    "content": (
                        "欢迎大家来到这里，**终于把咱们这个社区开起来了！**\n"
                        "这里坚持 **不卖课、不商业化、纯开源平等交流**，不管你是零基础还是资深开发者都非常欢迎。\n\n"
                        "🎁 **给大家准备了一份见面礼**：我专门为群里的朋友开源了一套免费学习项目 **`Open AI Playbook`**（从零基础搞懂 Agent / Harness、办公做 PPT 模板，到 Vibe Coding、Skills / MCP 实战全都有），也把我平时自用的三个免费开源工具一起放出来了。\n\n"
                        "📰 **每天同步最新一手 AI 动态**：以后我的 Agent 每天都会从 **X** 和海外最新平台抓取 **最近 48 小时内** 真正有用的新模型、Agent 工作流和硬核开源项目，翻译整理后发到 GitHub，同时也会同步推送到咱们这个飞书群里。\n\n"
                        "⭐ **真的希望大家能够支持一下我把开源社区一直跑下去**：方便的话可以去 **GitHub 上关注一下我的账号 `0xTaoZ`**，顺手给项目点个 **Star**，后续所有新工具、新 Skills 和更新日志都会第一时间发在上面！"
                    ),
                },
                {"tag": "hr"},
                {
                    "tag": "markdown",
                    "content": (
                        "**🚀 见面礼 & 开源三件套（全部免费开源）**\n"
                        "• **📚 Open AI Playbook**：专门为群友开源的零基础到进阶实战手册 + 每日 X 最新 AI 速报\n"
                        "• **🧩 OneBrain Rooms**：本地多 Agent 群聊工作台（复用本地已有订阅，一家限额自动换家接着干）\n"
                        "• **🧠 brain-recall**：跨会话共享记忆框架（双层 Raw-RAG，长对话实测省约 80.9% Token）\n"
                        "• **🛡️ dsh-aegis（DSH 破甲专项优化）**：专门针对 **学生党** 与 **红队 / 安全研究** 深度优化的零依赖开源工具，直达 Skill 层扫描、检测与破甲加固处理"
                    ),
                },
                {
                    "tag": "action",
                    "actions": [
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "⭐ 关注群主 GitHub (0xTaoZ)",
                            },
                            "type": "primary",
                            "url": GITHUB_PROFILE_URL,
                        },
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "🎁 领见面礼：开源 AI 手册 & 速报",
                            },
                            "type": "default",
                            "url": PLAYBOOK_GITHUB_URL,
                        },
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "🛡️ dsh-aegis（DSH 破甲）",
                            },
                            "type": "default",
                            "url": DSH_AEGIS_URL,
                        },
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "🧩 OneBrain 多 Agent",
                            },
                            "type": "default",
                            "url": ONEBRAIN_URL,
                        },
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "🧠 brain-recall 省 Token",
                            },
                            "type": "default",
                            "url": RECALL_URL,
                        },
                    ],
                },
                {"tag": "hr"},
                {
                    "tag": "note",
                    "elements": [
                        {
                            "tag": "plain_text",
                            "content": "📌 群内底线：1. 严禁卖课、收费引流与推广广告（违者清退）；2. 安全/红队相关技术仅限学习研究与授权演练；3. 水平高低一律平等，欢迎新朋友冒泡交流！",
                        }
                    ],
                },
            ],
        },
    }


PLAYBOOK_GITHUB_URL = "https://github.com/0xTaoZ/open-ai-playbook"
DAILY_GITHUB_URL = "https://github.com/0xTaoZ/open-ai-playbook/blob/main/04-%E6%AF%8F%E6%97%A5%E6%B5%B7%E5%A4%96%E5%BC%80%E6%BA%90%E9%80%9F%E6%8A%A5/README.md"


def build_digest_card(title: str, md_body: str) -> dict:
    return {
        "msg_type": "interactive",
        "card": {
            "config": {"wide_screen_mode": True},
            "header": {
                "title": {"tag": "plain_text", "content": title},
                "template": "turquoise",
            },
            "elements": [
                {"tag": "markdown", "content": md_body},
                {"tag": "hr"},
                {
                    "tag": "action",
                    "actions": [
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "⭐ 去 GitHub 看全文 & 点 Star",
                            },
                            "type": "primary",
                            "url": DAILY_GITHUB_URL,
                        },
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "📚 开源 AI 实战手册总目录",
                            },
                            "type": "default",
                            "url": PLAYBOOK_GITHUB_URL,
                        },
                    ],
                },
            ],
        },
    }


def gen_sign(timestamp: int, secret: str) -> str:
    string_to_sign = f"{timestamp}\n{secret}"
    hmac_code = hmac.new(
        string_to_sign.encode("utf-8"), digestmod=hashlib.sha256
    ).digest()
    return base64.b64encode(hmac_code).decode("utf-8")


def post_webhook(webhook_url: str, payload: dict, secret: str = "") -> dict:
    body = dict(payload)
    if secret:
        ts = int(time.time())
        body["timestamp"] = str(ts)
        body["sign"] = gen_sign(ts, secret)
    data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Push Feishu interactive cards via Webhook.")
    parser.add_argument("--mode", choices=["welcome", "digest"], default="welcome")
    parser.add_argument("--title", default="📰 每日海外开源 AI 速报")
    parser.add_argument("--file", help="Markdown file path for --mode digest")
    parser.add_argument("--env-file", help="Optional local KEY=VALUE file containing FEISHU_WEBHOOK_URL")
    args = parser.parse_args()

    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL", "").strip()
    webhook_secret = os.environ.get("FEISHU_WEBHOOK_SECRET", "").strip()
    if args.env_file and (not webhook_url or not webhook_secret):
        for line in Path(args.env_file).read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not webhook_url and stripped.startswith("FEISHU_WEBHOOK_URL="):
                webhook_url = stripped.split("=", 1)[1].strip()
            elif not webhook_secret and stripped.startswith("FEISHU_WEBHOOK_SECRET="):
                webhook_secret = stripped.split("=", 1)[1].strip()
    if not webhook_url:
        print("Error: FEISHU_WEBHOOK_URL environment variable is not set.", file=sys.stderr)
        return 2

    if args.mode == "welcome":
        payload = build_welcome_card()
    else:
        if not args.file:
            print("Error: --file is required for --mode digest.", file=sys.stderr)
            return 2
        md_body = Path(args.file).read_text(encoding="utf-8").strip()
        payload = build_digest_card(args.title, md_body)

    try:
        res = post_webhook(webhook_url, payload, webhook_secret)
    except urllib.error.URLError as exc:
        print(f"Network error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res.get("code", res.get("StatusCode", -1)) == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
