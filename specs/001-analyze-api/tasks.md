# Tasks: Analyze API

**Input**: Tài liệu thiết kế từ `/specs/001-analyze-api/`

**Prerequisites**: `spec.md`, `plan.md`, root `AGENTS.md`, `ViFood-KG-Builder/AGENTS.md`, Sys-docs liên quan và contract Backend-Builder/Builder-AIaaS/KG nếu có.

## Phase 1: AI4SE Context Preparation

**Goal**: Đưa task vào đúng ngữ cảnh trước khi Codex sửa hoặc review code.

- [ ] T001 Đọc root `AGENTS.md`, `ViFood-KG-Builder/AGENTS.md` và backend-builder contract.
- [ ] T002 Xác nhận Builder chỉ nhận ảnh/payload ảnh từ ViFood-API, không nhận S3 key.
- [ ] T003 Chọn skills: `vifood-debug-extraction-flow`, `vifood-contract-sync-check`, `vifood-refactor-scope-guard`, `vifood-ai4se-evidence-log`.

## Phase 2: Foundation Review

**Goal**: Xác định endpoint/client/service/linking/mapper/test bị ảnh hưởng và ranh giới kiến trúc cần giữ.

- [ ] T004 Rà soát `src/api/routes.py` và schema request analyze.
- [ ] T005 Rà soát validate request và error mapping của endpoint.
- [ ] T006 Rà soát tests reject storage-key-only request.

## Phase 3: User Stories Implementation And Review

**Goal**: Thực hiện hoặc rà soát từng user story theo thứ tự ưu tiên, mỗi story có kiểm chứng độc lập.

- [ ] T007 [US1] Kiểm tra request hợp lệ gọi được service phân tích.
- [ ] T008 [US1] Kiểm tra payload thiếu field bắt buộc bị reject.
- [ ] T009 [US2] Kiểm tra `s3_key`/`image_ref` không được chấp nhận làm input.
- [ ] T010 [US2] Kiểm tra endpoint không log ảnh/base64 đầy đủ.

## Phase 4: Contract And Security Verification

**Goal**: Kiểm tra contract Backend-Builder, Builder-AIaaS, KG linking và dữ liệu nhạy cảm trước khi chấp nhận.

- [ ] T011 Đối chiếu request/response schema với `Sys-docs/03-api-contracts` và project liên quan.
- [ ] T012 Kiểm tra không có secret, token, raw image/base64, raw Neo4j object, provenance/debug hoặc internal payload trong response/log public.
- [ ] T013 Kiểm tra flow không cho Builder đọc S3, lưu MongoDB history, quản lý user token hoặc gọi AIaaS sai schema.

## Phase 5: Verification And Human Confirmation

**Goal**: Kiểm chứng output AI bằng test/checklist và chờ người phát triển xác nhận.

- [ ] T014 Chạy `python -m pytest -q` hoặc test subset phù hợp với chức năng.
- [ ] T015 Nếu test không chạy được do môi trường, ghi blocker và dùng checklist review/contract thay thế tạm thời.
- [ ] T016 Người phát triển review hành vi cuối và xác nhận chấp nhận hoặc yêu cầu chỉnh tiếp.
- [ ] T017 Ghi evidence AI4SE: task id, prompt summary, file thay đổi, test/check result, lỗi phát hiện, vòng chỉnh sửa, mức sử dụng output AI và human confirmation.
