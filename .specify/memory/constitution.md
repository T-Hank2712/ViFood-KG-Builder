<!--
Sync Impact Report
Version change: 1.0.0 -> 1.1.0
Modified principles: AI4SE workflow, verification and evidence requirements clarified
Added sections: Verification And AI4SE Evidence
Removed sections: none
Templates requiring updates: feature specs, implementation plans, tasks
Follow-up tasks: keep Builder specs/evidence synchronized after contract changes
-->

# ViFood-KG-Builder Constitution

ViFood-KG-Builder là Builder runtime giữa ViFood-API, LLM-KIE 2 và Neo4j. Builder nhận ảnh từ Backend API, gọi AIaaS, normalize extraction, link entity với graph và trả response phân tích public cho Backend API.

## Core Principles

### I. Builder Is Internal Runtime Only

Builder MUST chỉ nhận request runtime từ ViFood-API. App iOS không gọi trực tiếp Builder. Builder không quản lý user/session/token, không lưu history MongoDB và không lưu ảnh vào S3/storage.

### II. Analyze Input Is Image Payload Only

Endpoint `/labels/analyze` MUST nhận ảnh/payload ảnh, `content_type`, `request_id` và metadata truy vết cần thiết. Builder MUST NOT nhận `s3_key`, `image_ref` hoặc storage key làm input phân tích và MUST NOT đọc ảnh từ S3 trong flow chuẩn.

### III. AIaaS Is The Only Inference Boundary

Builder MUST gọi LLM-KIE 2 qua `/extract-label` để lấy extraction JSON. Builder MUST NOT chạy model vision/LLM thay cho AIaaS trong runtime chuẩn. Builder phải validate AIaaS response trước normalize/linking.

### IV. KG Linking Uses Neo4j Contract

Builder MUST dùng Neo4j và KG contract để match/link nutrient, additive và ingredient. Builder không publish curated knowledge và không biến dữ liệu OCR/runtime từ một nhãn thành tri thức chuẩn nếu chưa qua ViFood-KC quality gate.

### V. Public Response Must Stay Clean

Builder response cho Backend API chỉ chứa dữ liệu phân tích public cần cho app. Builder MUST NOT trả KG contract version, release id, provenance nội bộ, source nodes, Wikidata raw detail, debug payload, raw graph payload hoặc internal errors/status.

### VI. Traceability And Verification Are Required

Mỗi thay đổi trong Builder MUST có đường truy vết từ spec/plan/tasks đến code, test/checklist, human confirmation và evidence. Các flow liên quan đến Backend API, AIaaS, Neo4j/KG contract hoặc response mapping MUST có test hoặc checklist cho success path và một failure path đại diện.

## Architecture Boundaries

- ViFood-API là caller runtime duy nhất của Builder.
- Builder nhận ảnh/payload ảnh và request metadata từ ViFood-API.
- AIaaS là LLM-KIE 2, nhận `image_base64` và `content_type` từ Builder.
- Neo4j dùng cho runtime linking/search of graph entities.
- ViFood-KC sở hữu curated knowledge, KG release và quality gate.
- Builder không truy cập S3/MongoDB/user token và không tạo response cuối cho app.

## Data Ownership

| Data | Owner |
|---|---|
| Runtime analyze request | ViFood-API -> Builder |
| Extraction JSON | LLM-KIE 2 / AIaaS |
| Normalized extraction | Builder |
| Runtime entity linking | Builder using Neo4j/KG contract |
| Curated knowledge and KG release | ViFood-KC |
| Label image storage | ViFood-API writes to S3 after Builder success |
| Scan history | ViFood-API writes to MongoDB |

## Development Workflow

- New work MUST start from a feature folder in `specs/NNN-feature-name`.
- `spec.md` MUST describe AI4SE context, user stories, acceptance scenarios, functional requirements, key entities and measurable success criteria.
- `plan.md` MUST record technical context, architecture decisions, constitution checks, AI4SE execution flow and verification strategy.
- `tasks.md` MUST break implementation into independently testable work items and include context preparation, Codex skill selection, verification, human confirmation and evidence logging.
- Mọi task Builder quan trọng phải đi qua flow AI4SE chuẩn:

```text
Tài liệu ngữ cảnh
  -> AGENTS.md
  -> Spec Kit spec/plan/tasks
  -> Codex Skills
  -> Codex triển khai/rà soát
  -> pytest/contract/manual verification
  -> Con người xác nhận
  -> Ghi evidence
```

## Verification And AI4SE Evidence

- Với thay đổi code, ưu tiên chạy `python -m pytest -q` hoặc test subset phù hợp.
- Với analyze API, kiểm tra input ảnh hợp lệ, reject `s3_key`/`image_ref` và không đọc S3.
- Với AIaaS client, kiểm tra request `image_base64`, `content_type`, `request_id`, timeout và invalid response.
- Với KG linking, kiểm tra nutrient/additive/ingredient có id khi match được và text-only khi không match.
- Với response mapping, kiểm tra không trả raw graph/debug/provenance/internal payload.
- Với mọi task AI4SE quan trọng, phải ghi evidence gồm context, prompt summary, file thay đổi, verification, lỗi phát hiện, chỉnh sửa và xác nhận của con người.

## Governance

This constitution supersedes ad-hoc notes where they conflict with Builder runtime behavior. Amendments require updating this file, reviewing affected feature specs, and recording the impact in the Sync Impact Report. SemVer applies to governance changes: MAJOR for incompatible principle changes, MINOR for new principles or materially expanded guidance, PATCH for clarifications.

**Version**: 1.1.0 | **Ratified**: 2026-08-13 | **Last Amended**: 2026-08-25
