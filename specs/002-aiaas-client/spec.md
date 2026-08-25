# Feature Specification: AIaaS Client

**Feature Branch**: `002-aiaas-client`

**Created**: 2026-06-19

**Status**: Đã duyệt cho quy trình AI4SE

**Input**: Mô tả của người dùng: "Builder gọi `LLM-KIE 2 /extract-label` bằng `request_id`, `image_base64`, `content_type`, áp dụng timeout/error mapping, validate response envelope và chuyển extraction `result` sang bước normalize/linking."

## AI4SE Context *(mandatory)*

- **Context Docs**: `Sys-docs/03-api-contracts/builder-aiaas-api.md`, `Sys-docs/07-aiaas`, `Sys-docs/05-components/builder.md`, `Sys-docs/08-testing/integration-tests.md`.
- **Agent Rules**: root `AGENTS.md` và `ViFood-KG-Builder/AGENTS.md`.
- **Spec Kit Artifacts**: `spec.md`, `plan.md`, `tasks.md` trong thư mục này.
- **Codex Skills**: `vifood-check-aiaas-contract`, `vifood-contract-sync-check`, `vifood-debug-extraction-flow`, `vifood-ai4se-evidence-log`.
- **Codex Role**: đọc ngữ cảnh, đối chiếu contract Backend-Builder/Builder-AIaaS/KG, sửa hoặc rà soát endpoint/client/service/linking/mapper/test đúng phạm vi và không phá ranh giới Builder.
- **Human Confirmation**: người phát triển review hành vi Builder, kết quả test/checklist và quyết định chấp nhận cuối.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Gọi AIaaS Bằng Ảnh Base64 (Priority: P1)

Builder chuẩn bị ảnh và gọi AIaaS đúng schema inference.

**Why this priority**: AIaaS là boundary inference duy nhất trong runtime.

**Independent Test**: Mock AIaaS và xác nhận request chứa `request_id`, `image_base64`, `content_type`.

**Acceptance Scenarios**:

1. **Given** ảnh hợp lệ, **When** Builder gọi AIaaS, **Then** request đúng schema AIaaS.
2. **Given** content type hợp lệ, **When** gửi request, **Then** AIaaS nhận đúng content type từ Backend API.

---

### User Story 2 - Xử Lý Timeout Và Response Sai Schema (Priority: P1)

Builder dừng pipeline khi AIaaS timeout, lỗi hoặc trả schema không hợp lệ.

**Why this priority**: Không được đưa output AI sai vào bước linking graph.

**Independent Test**: Mock timeout, HTTP error và invalid JSON/schema để xác nhận không chạy normalize/linking.

**Acceptance Scenarios**:

1. **Given** AIaaS timeout, **When** Builder xử lý, **Then** Builder trả lỗi có cấu trúc cho Backend API.
2. **Given** AIaaS response sai schema, **When** Builder validate, **Then** pipeline dừng trước graph linking.

---

### User Story 3 - Nhận Field-Level Invalid Result Từ AIaaS (Priority: P1)

Builder nhận `result` từ AIaaS có thể chứa field-level `invalid_result` cho các trường model không trích xuất được.

**Why this priority**: Field `invalid_result` là tín hiệu contract hợp lệ, nhưng không được xử lý như dữ liệu trích xuất đúng.

**Independent Test**: Mock AIaaS trả `status=completed` với `ingredients`, `additives`, `nutritions` hoặc `warning` là object `invalid_result`.

**Acceptance Scenarios**:

1. **Given** AIaaS trả top-level `status=completed`, **When** `result.ingredients.status=invalid_result`, **Then** Builder vẫn nhận response nhưng không đưa field đó đi linking.
2. **Given** `result.warning.status=invalid_result`, **When** build final response, **Then** Builder không đưa warning invalid vào response public.

### Edge Cases

- Builder không nhận `s3_key`, `image_ref` hoặc storage key làm input phân tích.
- Builder không đọc S3, không lưu MongoDB history và không quản lý token người dùng.
- Builder không trả raw graph, provenance, source nodes, debug payload hoặc internal error details trong response public.
- Contract thay đổi phải được đối chiếu với `Sys-docs/03-api-contracts` và các project liên quan.
- Field-level `invalid_result` trong `result` không phải lỗi top-level của AIaaS, nhưng phải bị bỏ qua ở bước normalize/link/final response.
- Không log ảnh/base64 đầy đủ, secret, API key hoặc Neo4j credential.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Builder PHẢI gọi AIaaS `/extract-label` bằng `request_id`, `image_base64`, `content_type`.
- **FR-002**: Builder PHẢI encode/chuẩn bị ảnh từ payload Backend API trước khi gọi AIaaS.
- **FR-003**: Builder PHẢI lấy AIaaS URL/timeout từ env/config.
- **FR-004**: Builder PHẢI validate AIaaS success response trước khi normalize/linking.
- **FR-005**: Builder PHẢI map lỗi AIaaS timeout/HTTP/schema thành lỗi có kiểm soát.
- **FR-006**: Builder KHÔNG ĐƯỢC tự chạy model vision/LLM thay AIaaS.
- **FR-007**: Builder PHẢI nhận diện field-level `invalid_result` trong `result`.
- **FR-008**: Builder KHÔNG ĐƯỢC đưa field-level `invalid_result` vào linking hoặc final public response như dữ liệu hợp lệ.

### Key Entities

- **KieModelClient**: client nội bộ gọi LLM-KIE 2.
- **AiaasExtractionRequest**: request gửi sang AIaaS.
- **AiaasExtraction**: extraction JSON ban đầu từ AIaaS.
- **FieldInvalidResult**: object trong `result` có `status=invalid_result`, biểu thị một field không trích xuất được.
- **AiaasFailure**: timeout/HTTP/schema error được map cho Backend API.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: AIaaS mock nhận đúng request schema.
- **SC-002**: Request có `request_id` được truyền xuyên suốt.
- **SC-003**: AIaaS failure không đi tiếp sang linking.
- **SC-004**: Invalid AIaaS response bị chặn.
- **SC-005**: Field-level `invalid_result` không đi vào linking hoặc final response public.
- **SC-006**: Pytest AIaaS client pass.
- **SC-007**: Evidence AI4SE ghi rõ Builder không tự chạy model.

## Assumptions

- ViFood-API là caller runtime duy nhất của Builder.
- LLM-KIE 2 là AIaaS inference boundary duy nhất.
- Neo4j/KG contract là nguồn linking runtime; curated knowledge thuộc ViFood-KC.
