# mcp-server-webhook-debugger

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A **Model Context Protocol (MCP)** server for verifying HMAC webhook signatures, inspecting S2S callback payloads, and testing webhook endpoints.

## 🛠️ Available Tools
| Tool | Description |
| :--- | :--- |
| `verify_hmac_signature` | Validates an HMAC-SHA256 webhook signature against a raw payload and secret. |
| `inspect_webhook_payload` | Parses and summarizes JSON webhook event types and timestamps. |

## 📄 License
MIT © [Biswajit Kundu](https://biswajitkundu.com)
