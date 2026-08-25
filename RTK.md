# RTK - Rust Token Killer

**Usage**: Token-optimized CLI proxy for shell commands.

RTK là công cụ phụ trợ cho Codex/AI agent khi chạy lệnh trong project `ViFood-KG-Builder`. RTK giúp rút gọn output test, service log và integration diagnostics.

RTK không phải dependency runtime của Builder.

## Rule

Ưu tiên prefix các lệnh shell bằng `rtk`.

Examples:

```bash
rtk git status
rtk python -m pytest -q
rtk uvicorn src.app:app --host 0.0.0.0 --port 8002 --reload
```

## Khi Cần Output Đầy Đủ

```bash
rtk proxy python -m pytest -q
```

## Meta Commands

```bash
rtk gain            # Token savings analytics
rtk gain --history  # Recent command savings history
rtk proxy <cmd>     # Run raw command without filtering
```

## Verification

```bash
rtk --version
rtk gain
which rtk
```
