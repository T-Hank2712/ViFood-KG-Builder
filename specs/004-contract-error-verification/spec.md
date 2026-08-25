# Feature Specification: Contract Error Verification

**Feature Branch**: `004-contract-error-verification`

**Created**: 2026-07-02

**Status**: Đã duyệt cho quy trình AI4SE

**Input**: Mô tả của người dùng: "Mọi thay đổi trong Builder phải được kiểm chứng với contract Backend-Builder, Builder-AIaaS, KG linking, error mapping, pytest và human confirmation trước khi chấp nhận."

## AI4SE Context *(mandatory)*

- **Context Docs**: `Sys-docs/03-api-contracts`, `Sys-docs/06-ai4se/verification-process.md`, `Sys-docs/08-testing`, `Sys-docs/10-thesis-support`.
- **Agent Rules**: root `AGENTS.md` và `ViFood-KG-Builder/AGENTS.md`.
- **Spec Kit Artifacts**: `spec.md`, `plan.md`, `tasks.md` trong thư mục này.
- **Codex Skills**: `vifood-debug-extraction-flow`, `vifood-contract-sync-check`, `vifood-check-aiaas-contract`, `vifood-kg-linking-check`, `vifood-ai4se-evidence-log`.
- **Codex Role**: đọc ngữ cảnh, đối chiếu contract Backend-Builder/Builder-AIaaS/KG, sửa hoặc rà soát endpoint/client/service/linking/mapper/test đúng phạm vi và không phá ranh giới Builder.
- **Human Confirmation**: người phát triển review hành vi Builder, kết quả test/checklist và quyết định chấp nhận cuối.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Kiểm Chứng Contract End-to-End Của Builder (Priority: P1)

Developer kiểm tra Builder khớp contract với Backend API, AIaaS và Neo4j/KG contract.

**Why this priority**: Builder nằm giữa nhiều service nên lệch schema rất dễ làm app không hiển thị dữ liệu.

**Independent Test**: Chạy pytest hoặc checklist mock API/AIaaS/graph để xác nhận contract.

**Acceptance Scenarios**:

1. **Given** Builder đổi response, **When** kiểm chứng contract, **Then** Backend API và app-facing schema vẫn khớp.
2. **Given** AIaaS output thay đổi, **When** Builder validate, **Then** lỗi được phát hiện trước khi response public.
3. **Given** AIaaS trả field-level `invalid_result`, **When** Builder kiểm chứng contract, **Then** field đó không được link hoặc trả public như dữ liệu hợp lệ.

---

### User Story 2 - Kiểm Chứng Lỗi Và Dữ Liệu Nhạy Cảm (Priority: P1)

Developer kiểm tra Builder không trả lỗi nội bộ, không log ảnh/base64 đầy đủ và không lộ credential.

**Why this priority**: Builder xử lý ảnh và graph nên log/error phải có kiểm soát.

**Independent Test**: Chạy secret scan và error mapping review cho các lỗi AIaaS/graph/schema.

**Acceptance Scenarios**:

1. **Given** AIaaS hoặc Neo4j lỗi, **When** Builder map lỗi, **Then** response không chứa stack trace/internal URL.
2. **Given** request có ảnh base64, **When** log, **Then** không log full image payload.

### Edge Cases

- Builder không nhận `s3_key`, `image_ref` hoặc storage key làm input phân tích.
- Builder không đọc S3, không lưu MongoDB history và không quản lý token người dùng.
- Builder không trả raw graph, provenance, source nodes, debug payload hoặc internal error details trong response public.
- Contract thay đổi phải được đối chiếu với `Sys-docs/03-api-contracts` và các project liên quan.
- Contract field-level `invalid_result` phải được kiểm chứng bằng test hoặc checklist khi AIaaS/Builder response thay đổi.
- Không log ảnh/base64 đầy đủ, secret, API key hoặc Neo4j credential.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Mỗi task Builder PHẢI xác định contract Backend-Builder, Builder-AIaaS và KG contract liên quan.
- **FR-002**: Mỗi thay đổi response PHẢI kiểm tra không phá schema public cho Backend API.
- **FR-003**: Mỗi thay đổi linking PHẢI kiểm tra id/text-only behavior.
- **FR-004**: Mỗi thay đổi lỗi/log PHẢI kiểm tra không lộ secret, raw base64, raw graph hoặc stack trace.
- **FR-005**: Mỗi thay đổi code PHẢI chạy `python -m pytest -q` hoặc ghi blocker môi trường.
- **FR-006**: Mỗi task AI4SE PHẢI ghi evidence và chờ human confirmation.
- **FR-007**: Mỗi thay đổi AIaaS result contract PHẢI kiểm tra field-level `invalid_result` không vào linking/final response.

### Key Entities

- **ContractCheck**: đối chiếu schema giữa Backend, Builder, AIaaS và KG.
- **FieldInvalidResultCheck**: kiểm tra field AIaaS không trích xuất được bị bỏ qua đúng cách.
- **ErrorMappingCheck**: kiểm tra lỗi public từ downstream/internal failure.
- **SecurityLogCheck**: kiểm tra log/response không lộ dữ liệu nhạy cảm.
- **HumanConfirmation**: quyết định chấp nhận cuối của người phát triển.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Contract mismatch được phát hiện trước khi chấp nhận.
- **SC-002**: Error mapping không lộ internal payload.
- **SC-003**: Secret/base64/raw graph không xuất hiện trong log/response public.
- **SC-004**: Pytest hoặc blocker được ghi nhận.
- **SC-005**: Field-level `invalid_result` không xuất hiện trong response public.
- **SC-006**: Human confirmation được ghi vào evidence.
- **SC-007**: Evidence AI4SE có task id, file, test và kết quả.

## Assumptions

- ViFood-API là caller runtime duy nhất của Builder.
- LLM-KIE 2 là AIaaS inference boundary duy nhất.
- Neo4j/KG contract là nguồn linking runtime; curated knowledge thuộc ViFood-KC.
