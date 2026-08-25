# Implementation Plan: AIaaS Client

**Branch**: `002-aiaas-client` | **Date**: 2026-06-19 | **Spec**: `spec.md`

**Input**: Đặc tả chức năng từ `/specs/002-aiaas-client/spec.md`

## Summary

Chuẩn hóa và kiểm chứng chức năng `AIaaS Client` của ViFood-KG-Builder theo flow AI4SE: gọi AIaaS đúng request schema, kiểm tra response envelope, phân biệt top-level failure với field-level `invalid_result`, chạy pytest/contract checks, sau đó chờ người phát triển xác nhận và ghi evidence.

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
- Với AIaaS client, kiểm tra request schema, timeout/error mapping, invalid response không đi tiếp pipeline và field-level `invalid_result` được truyền sang normalize như tín hiệu bỏ qua field.
- Với normalize/link/response, kiểm tra nutrient/additive/ingredient linking, text-only fallback và no raw graph/debug payload.
- Với security/logging, kiểm tra không log full image/base64, secret hoặc credential.
- Ghi kết quả test, blocker hoặc checklist thủ công vào evidence log.

## Project Structure

```text
src/services/kie_model_client.py
src/services/product_label_service.py
src/config/settings.py
tests/test_product_label_runtime.py
```

**Structure Decision**: Dùng kiến trúc hiện có: `src/api` nhận request, `src/services` điều phối AIaaS/mapper, `src/load` xử lý KG linking/Neo4j, `src/schemas` định nghĩa contract và `tests` kiểm chứng hành vi. Không thêm dependency S3/MongoDB/user token vào Builder runtime.

## Complexity Tracking

Không có vi phạm constitution được chấp nhận. Nếu phát hiện lệch flow hoặc contract, phải cập nhật spec/task và sửa code/docs trước khi human confirmation.
