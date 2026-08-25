# Tasks: Normalize Link Response

**Input**: Tài liệu thiết kế từ `/specs/003-normalize-link-response/`

**Prerequisites**: `spec.md`, `plan.md`, root `AGENTS.md`, `ViFood-KG-Builder/AGENTS.md`, Sys-docs liên quan và contract Backend-Builder/Builder-AIaaS/KG nếu có.

## Phase 1: AI4SE Context Preparation

**Goal**: Đưa task vào đúng ngữ cảnh trước khi Codex sửa hoặc review code.

- [ ] T001 Đọc KG contract docs, Builder AGENTS và Knowledge Core boundary.
- [ ] T002 Xác nhận Builder chỉ link runtime, không publish curated knowledge.
- [ ] T003 Chọn skills: `vifood-kg-linking-check`, `vifood-contract-sync-check`, `vifood-thesis-consistency-check`, `vifood-ai4se-evidence-log`.

## Phase 2: Foundation Review

**Goal**: Xác định endpoint/client/service/linking/mapper/test bị ảnh hưởng và ranh giới kiến trúc cần giữ.

- [ ] T004 Rà soát sync services cho nutrient/additive/ingredient.
- [ ] T005 Rà soát `KGContractLoader` và runtime Neo4j service.
- [ ] T006 Rà soát final response mapper không trả debug/provenance.
- [ ] T007 Rà soát helper nhận diện field-level `invalid_result`.

## Phase 3: User Stories Implementation And Review

**Goal**: Thực hiện hoặc rà soát từng user story theo thứ tự ưu tiên, mỗi story có kiểm chứng độc lập.

- [ ] T008 [US1] Kiểm tra normalize AIaaS extraction fixture.
- [ ] T009 [US1] Kiểm tra nutrient/additive/ingredient match graph đúng ưu tiên.
- [ ] T010 [US1] Kiểm tra field-level `invalid_result` không đi vào nutrient/additive/ingredient sync.
- [ ] T011 [US2] Kiểm tra fallback text-only khi không match.
- [ ] T012 [US2] Kiểm tra final response public không chứa raw graph/debug payload.
- [ ] T013 [US2] Kiểm tra final response public không chứa field-level `invalid_result`.

## Phase 4: Contract And Security Verification

**Goal**: Kiểm tra contract Backend-Builder, Builder-AIaaS, KG linking và dữ liệu nhạy cảm trước khi chấp nhận.

- [ ] T014 Đối chiếu request/response schema với `Sys-docs/03-api-contracts` và project liên quan.
- [ ] T015 Kiểm tra không có secret, token, raw image/base64, raw Neo4j object, provenance/debug hoặc internal payload trong response/log public.
- [ ] T016 Kiểm tra flow không cho Builder đọc S3, lưu MongoDB history, quản lý user token hoặc gọi AIaaS sai schema.

## Phase 5: Verification And Human Confirmation

**Goal**: Kiểm chứng output AI bằng test/checklist và chờ người phát triển xác nhận.

- [ ] T017 Chạy `python -m pytest -q` hoặc test subset phù hợp với chức năng.
- [ ] T018 Nếu test không chạy được do môi trường, ghi blocker và dùng checklist review/contract thay thế tạm thời.
- [ ] T019 Người phát triển review hành vi cuối và xác nhận chấp nhận hoặc yêu cầu chỉnh tiếp.
- [ ] T020 Ghi evidence AI4SE: task id, prompt summary, file thay đổi, test/check result, lỗi phát hiện, vòng chỉnh sửa, mức sử dụng output AI và human confirmation.
