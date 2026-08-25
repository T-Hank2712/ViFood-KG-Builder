# Implementation Plan: Normalize Link Response

**Branch**: `003-normalize-link-response` | **Date**: 2026-06-27 | **Spec**: `spec.md`

**Input**: Đặc tả chức năng từ `/specs/003-normalize-link-response/spec.md`

## Summary

Chuẩn hóa và kiểm chứng chức năng `Normalize Link Response` của ViFood-KG-Builder theo flow AI4SE: bắt đầu từ Sys-docs và AGENTS, dùng Spec Kit artifacts, chọn Codex skills đúng phạm vi, thực hiện hoặc rà soát code Builder, chạy pytest/contract checks, sau đó chờ người phát triển xác nhận và ghi evidence.

## Technical Context

**Language/Version**: Python/FastAPI  
**Primary Dependencies**: FastAPI, Pydantic, httpx, pytest, Neo4j service/repository layer hiện có  
**Storage**: Neo4j chỉ phục vụ linking/runtime graph; Builder không lưu S3 và không lưu MongoDB history  
**Testing**: `python -m pytest -q`, AIaaS mock, graph/repository mock, contract checklist khi cần  
**Target Platform**: Internal Builder service  
**Project Type**: backend/internal-service  
**Performance Goals**: Pipeline có timeout downstream rõ ràng, không treo request khi AIaaS/Neo4j lỗi.  
**Constraints**: Builder không đọc S3, không nhận storage key, không gọi app, không quản lý user/history, không chạy model thay AIaaS.  
**Scale/Scope**: Một chức năng Builder có thể kiểm chứng độc lập bằng pytest hoặc checklist thủ công.

## Constitution Check

- Builder chỉ nhận request từ ViFood-API: PASS.
- `/labels/analyze` nhận ảnh/payload ảnh, không nhận `s3_key`/`image_ref`: REQUIRED.
- AIaaS là inference boundary duy nhất: REQUIRED.
- Neo4j/KG contract chỉ dùng cho linking runtime, không publish curated knowledge: REQUIRED.
- Response public không chứa raw graph/debug/provenance nội bộ: REQUIRED.
- Task phải truy vết được từ spec/plan/tasks đến test và human confirmation: REQUIRED.

## AI4SE Execution Flow

```text
Sys-docs + root AGENTS.md + ViFood-KG-Builder/AGENTS.md
  -> spec.md này
  -> plan.md này
  -> tasks.md
  -> Codex Skills được chọn
  -> Codex triển khai/rà soát
  -> pytest/contract/manual verification
  -> con người xác nhận
  -> ghi evidence AI4SE
```

## Verification Strategy

- Chạy `python -m pytest -q` sau thay đổi code Builder nếu môi trường cho phép.
- Với analyze API, kiểm tra request ảnh hợp lệ, reject `s3_key`/`image_ref`, error mapping.
- Với AIaaS client, kiểm tra request schema, timeout/error mapping và invalid response không đi tiếp pipeline.
- Với normalize/link/response, kiểm tra nutrient/additive/ingredient linking, text-only fallback và no raw graph/debug payload.
- Với security/logging, kiểm tra không log full image/base64, secret hoặc credential.
- Ghi kết quả test, blocker hoặc checklist thủ công vào evidence log.

## Project Structure

```text
src/load/runtime_neo4j_service.py
src/load/nutrient_sync_service.py
src/load/additive_sync_service.py
src/load/ingredient_sync_service.py
src/load/kg_contract.py
src/services/final_label_response_mapper.py
tests/test_kg_contract.py
tests/test_product_label_runtime.py
```

**Structure Decision**: Dùng kiến trúc hiện có: `src/api` nhận request, `src/services` điều phối AIaaS/mapper, `src/load` xử lý KG linking/Neo4j, `src/schemas` định nghĩa contract và `tests` kiểm chứng hành vi. Không thêm dependency S3/MongoDB/user token vào Builder runtime.

## Complexity Tracking

Không có vi phạm constitution được chấp nhận. Nếu phát hiện lệch flow hoặc contract, phải cập nhật spec/task và sửa code/docs trước khi human confirmation.
