# Feature Specification: Normalize Link Response

**Feature Branch**: `003-normalize-link-response`

**Created**: 2026-06-27

**Status**: Đã duyệt cho quy trình AI4SE

**Input**: Mô tả của người dùng: "Builder normalize extraction JSON từ AIaaS, bỏ qua field-level `invalid_result`, link nutrient/additive/ingredient hợp lệ với Neo4j/KG contract và build response phân tích public cho Backend API."

## AI4SE Context *(mandatory)*

- **Context Docs**: `Sys-docs/03-api-contracts/backend-builder-api.md`, `Sys-docs/04-data-models/knowledge-graph-model.md`, `Sys-docs/05-components/builder.md`, `Sys-docs/05-components/knowledge-core.md`.
- **Agent Rules**: root `AGENTS.md` và `ViFood-KG-Builder/AGENTS.md`.
- **Spec Kit Artifacts**: `spec.md`, `plan.md`, `tasks.md` trong thư mục này.
- **Codex Skills**: `vifood-kg-linking-check`, `vifood-contract-sync-check`, `vifood-thesis-consistency-check`, `vifood-ai4se-evidence-log`.
- **Codex Role**: đọc ngữ cảnh, đối chiếu contract Backend-Builder/Builder-AIaaS/KG, sửa hoặc rà soát endpoint/client/service/linking/mapper/test đúng phạm vi và không phá ranh giới Builder.
- **Human Confirmation**: người phát triển review hành vi Builder, kết quả test/checklist và quyết định chấp nhận cuối.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Normalize Extraction (Priority: P1)

Builder chuẩn hóa extraction JSON từ AIaaS thành cấu trúc có thể link.

**Why this priority**: AIaaS chỉ trả extraction ban đầu; Builder chịu trách nhiệm chuẩn hóa.

**Independent Test**: Dùng fixture AIaaS response và xác nhận output normalized không mất field public.

**Acceptance Scenarios**:

1. **Given** AIaaS extraction có ingredients/additives/nutritions, **When** Builder normalize, **Then** dữ liệu được chuẩn hóa thành item public.
2. **Given** field thiếu, rỗng hoặc có `status=invalid_result`, **When** normalize, **Then** Builder bỏ qua an toàn và không link field đó như dữ liệu hợp lệ.

---

### User Story 2 - Link Với Neo4j Và Build Public Response (Priority: P1)

Builder link entity với Neo4j/KG contract và trả response public cho Backend API.

**Why this priority**: Đây là giá trị chính của Builder so với AIaaS raw extraction.

**Independent Test**: Mock Neo4j/KG repository và xác nhận response có id khi match được, text-only khi không match.

**Acceptance Scenarios**:

1. **Given** nutrient/additive/ingredient match graph, **When** build response, **Then** item có id public để app mở detail qua API.
2. **Given** item không match graph, **When** build response, **Then** Builder trả text-only item, không tạo id giả.
3. **Given** AIaaS field có `status=invalid_result`, **When** build response, **Then** Builder không đưa field đó vào response public.

### Edge Cases

- Builder không nhận `s3_key`, `image_ref` hoặc storage key làm input phân tích.
- Builder không đọc S3, không lưu MongoDB history và không quản lý token người dùng.
- Builder không trả raw graph, provenance, source nodes, debug payload hoặc internal error details trong response public.
- Contract thay đổi phải được đối chiếu với `Sys-docs/03-api-contracts` và các project liên quan.
- Field-level `invalid_result` từ AIaaS phải bị bỏ qua trong sync services và final response mapper.
- Không log ảnh/base64 đầy đủ, secret, API key hoặc Neo4j credential.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Builder PHẢI normalize AIaaS extraction trước graph linking.
- **FR-002**: Builder PHẢI link nutrient, additive và ingredient bằng Neo4j/KG contract.
- **FR-003**: Builder PHẢI ưu tiên mã/alias/tên chuẩn theo từng loại entity.
- **FR-004**: Builder KHÔNG ĐƯỢC tạo tri thức chuẩn mới từ một nhãn runtime nếu chưa qua ViFood-KC quality gate.
- **FR-005**: Builder PHẢI trả public response không chứa raw graph/debug/provenance nội bộ.
- **FR-006**: Builder PHẢI trả text-only item khi không match được entity thay vì id giả.
- **FR-007**: Builder PHẢI bỏ qua field-level `invalid_result` trước khi sync nutrient/additive/ingredient.
- **FR-008**: Builder PHẢI không đưa field-level `invalid_result` vào final response public.

### Key Entities

- **NormalizedExtraction**: dữ liệu AIaaS đã chuẩn hóa.
- **LinkedEntityItem**: item có id/name/type khi match graph.
- **TextOnlyItem**: item chỉ có text khi không match graph.
- **FieldInvalidResult**: field AIaaS không trích xuất được và không được xử lý như dữ liệu hợp lệ.
- **FinalLabelResponse**: response phân tích public trả cho Backend API.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Extraction được normalize ổn định.
- **SC-002**: Entity match graph có id hợp lệ.
- **SC-003**: Entity không match không tạo id giả.
- **SC-004**: Response không chứa provenance/debug/raw graph.
- **SC-005**: Response không chứa field-level `invalid_result`.
- **SC-006**: Pytest KG/link/runtime pass.
- **SC-007**: Evidence AI4SE ghi rõ Neo4j ownership và KG contract.

## Assumptions

- ViFood-API là caller runtime duy nhất của Builder.
- LLM-KIE 2 là AIaaS inference boundary duy nhất.
- Neo4j/KG contract là nguồn linking runtime; curated knowledge thuộc ViFood-KC.
