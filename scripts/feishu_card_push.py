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
                    "content": "🎉 欢迎来到开源 AI 社区 · 开源手册与项目入口",
                },
                "template": "blue",
            },
            "elements": [
                {
                    "tag": "markdown",
                    "content": (
                        "欢迎各位同频的伙伴！不管你目前技术水平高低，这里都坚持 **不卖课、不商业化、纯开源平等交流**。\n\n"
                        "⭐ **所有免费开源手册、工具包、更新日志、Skills 源码以及每日从 X 与海外社区抓取的最新 AI 速报，都会持续开源发布在我的 GitHub 仓库**（每日最新新闻也会同步推送到本飞书群，方便大家第一时间看）。\n"
                        "希望大家多多支持我把开源社区一直做下去，欢迎去 **GitHub 搜索 `0xTaoZ`** 点个 **Follow 和 Star**！"
                    ),
                },
                {"tag": "hr"},
                {
                    "tag": "markdown",
                    "content": (
                        "**🚀 开源手册 & 重点开源三件套（全部免费开源，直接可访问）**\n"
                        "• **📚 Open AI Playbook（开源实战手册）**：零基础大白话入门（Agent/Harness/MCP/Skills）、6 套办公与 PPT 模板、Vibe Coding 指南、精选 Skills 宝库与每日海外 X 速报\n"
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
                                "content": "📚 开源 AI 实战手册 & 每日速报",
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
