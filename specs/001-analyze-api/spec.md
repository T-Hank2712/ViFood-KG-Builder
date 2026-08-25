# Feature Specification: Analyze API

**Feature Branch**: `001-analyze-api`

**Created**: 2026-06-10

**Status**: Đã duyệt cho quy trình AI4SE

**Input**: Mô tả của người dùng: "Builder cung cấp endpoint nội bộ `/labels/analyze` để nhận ảnh/payload ảnh từ ViFood-API, validate request và khởi động pipeline phân tích nhãn."

## AI4SE Context *(mandatory)*

- **Context Docs**: `Sys-docs/03-api-contracts/backend-builder-api.md`, `Sys-docs/05-components/builder.md`, `Sys-docs/06-ai4se`, `Sys-docs/08-testing/integration-tests.md`.
- **Agent Rules**: root `AGENTS.md` và `ViFood-KG-Builder/AGENTS.md`.
- **Spec Kit Artifacts**: `spec.md`, `plan.md`, `tasks.md` trong thư mục này.
- **Codex Skills**: `vifood-debug-extraction-flow`, `vifood-contract-sync-check`, `vifood-refactor-scope-guard`, `vifood-ai4se-evidence-log`.
- **Codex Role**: đọc ngữ cảnh, đối chiếu contract Backend-Builder/Builder-AIaaS/KG, sửa hoặc rà soát endpoint/client/service/linking/mapper/test đúng phạm vi và không phá ranh giới Builder.
- **Human Confirmation**: người phát triển review hành vi Builder, kết quả test/checklist và quyết định chấp nhận cuối.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Nhận Request Ảnh Từ Backend API (Priority: P1)

Backend API gửi ảnh nhãn đã nhận từ app đến Builder để phân tích.

**Why this priority**: Đây là điểm vào runtime duy nhất của Builder trong flow scan.

**Independent Test**: Gửi request `/labels/analyze` với `request_id`, `image_base64`, `content_type` hợp lệ và xác nhận Builder gọi service phân tích.

**Acceptance Scenarios**:

1. **Given** request có ảnh, content type và request id hợp lệ, **When** Backend gọi `/labels/analyze`, **Then** Builder tạo analysis request nội bộ.
2. **Given** request thiếu field bắt buộc, **When** endpoint validate, **Then** Builder trả lỗi validation có kiểm soát.

---

### User Story 2 - Từ Chối Storage Key Làm Input (Priority: P1)

Builder không nhận `s3_key`, `image_ref` hoặc storage key thay cho ảnh.

**Why this priority**: Giữ đúng ranh giới: API lưu S3 sau khi Builder thành công, Builder không đọc S3.

**Independent Test**: Gửi payload chỉ có `s3_key` hoặc `image_ref` và xác nhận bị reject trước khi gọi AIaaS.

**Acceptance Scenarios**:

1. **Given** payload chỉ có `s3_key`, **When** gọi `/labels/analyze`, **Then** Builder trả 422/400 và không gọi AIaaS.
2. **Given** payload có `image_ref`, **When** gọi endpoint, **Then** Builder không dùng field đó để phân tích.

### Edge Cases

- Builder không nhận `s3_key`, `image_ref` hoặc storage key làm input phân tích.
- Builder không đọc S3, không lưu MongoDB history và không quản lý token người dùng.
- Builder không trả raw graph, provenance, source nodes, debug payload hoặc internal error details trong response public.
- Contract thay đổi phải được đối chiếu với `Sys-docs/03-api-contracts` và các project liên quan.
- Không log ảnh/base64 đầy đủ, secret, API key hoặc Neo4j credential.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Builder PHẢI expose endpoint nội bộ `/labels/analyze`.
- **FR-002**: Builder PHẢI nhận `request_id`, `image_base64`, `content_type` và metadata truy vết nếu có.
- **FR-003**: Builder PHẢI validate request shape trước khi gọi AIaaS.
- **FR-004**: Builder KHÔNG ĐƯỢC nhận `s3_key`, `image_ref` hoặc storage key làm input phân tích.
- **FR-005**: Builder KHÔNG ĐƯỢC đọc ảnh từ S3/storage trong flow chuẩn.
- **FR-006**: Builder PHẢI map lỗi validation thành response lỗi có kiểm soát cho Backend API.

### Key Entities

- **ProductLabelAnalyzeRequest**: request nội bộ từ Backend API đến Builder.
- **ImagePayload**: ảnh base64 và content type dùng cho AIaaS.
- **RequestTrace**: request id/metadata để truy vết pipeline.
- **AnalyzeEndpointResult**: kết quả phân tích Builder trả về Backend API.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Request ảnh hợp lệ được Builder chấp nhận.
- **SC-002**: Payload chỉ có `s3_key` hoặc `image_ref` bị reject.
- **SC-003**: Builder không truy cập S3 trong flow analyze.
- **SC-004**: Lỗi input được map có kiểm soát.
- **SC-005**: Pytest endpoint/runtime liên quan pass.
- **SC-006**: Evidence AI4SE ghi rõ contract Backend-Builder.

## Assumptions

- ViFood-API là caller runtime duy nhất của Builder.
- LLM-KIE 2 là AIaaS inference boundary duy nhất.
- Neo4j/KG contract là nguồn linking runtime; curated knowledge thuộc ViFood-KC.
