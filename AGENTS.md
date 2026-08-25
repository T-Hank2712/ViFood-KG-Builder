# AGENTS.md - ViFood-KG-Builder

File này hướng dẫn AI agent khi làm việc trong `ViFood-KG-Builder`. Luôn đọc file root `../AGENTS.md` trước, sau đó đọc file này để nắm quy tắc riêng của Builder.

## Project Role

`ViFood-KG-Builder` là Builder runtime giữa `ViFood-API`, `LLM-KIE 2` và Neo4j. Service/module này nhận ảnh từ Backend API, gọi AIaaS, normalize extraction, link graph và tạo response phân tích trả về cho Backend API.

Builder không phải AIaaS chính. AIaaS chính là `LLM-KIE 2`.

Builder không phải Knowledge Core. Knowledge Core là `ViFood-KC`.

Builder được tính là một phần backend/server-side ở mức báo cáo tổng quát, nhưng trong luồng kỹ thuật phải được tách rõ khỏi Backend API.

## Architecture Rules

- Builder nhận request nội bộ từ `ViFood-API`.
- Endpoint chính: `/labels/analyze`.
- Input chính từ Backend API: ảnh/payload ảnh, `content_type`, `request_id` và metadata truy vết cần thiết.
- Builder không nhận `s3_key` hoặc `image_ref` làm input phân tích.
- Builder không đọc ảnh từ S3/storage trong luồng phân tích chuẩn.
- Builder encode/chuẩn bị ảnh thành base64 và gọi `LLM-KIE 2 /extract-label`.
- Builder không nhận token người dùng mobile.
- Builder không quản lý user/session/history.
- Builder không lưu MongoDB.
- Builder không lưu ảnh vào S3/storage.
- Builder dùng Neo4j và KG contract để match/link entity.
- Builder tạo response phân tích public cho Backend API.

## Data Flow

```text
Ảnh từ Backend API
  -> validate request
  -> KieModelClient.extract_label
  -> extraction JSON
  -> normalize extraction
  -> Nutrient flow
  -> Additive flow
  -> Ingredient flow
  -> Neo4j/KG contract
  -> build response phân tích
  -> trả về Backend API
```

## KG Rules

- Nutrient ưu tiên match canonical graph bằng external code/INFOODS tagname, tên chuẩn hoặc alias.
- Additive ưu tiên match INS/E-code, tên chuẩn hoặc alias.
- Ingredient xử lý theo graph-first, Wikidata QID và fallback có kiểm soát.
- Curated knowledge canonical thuộc `ViFood-KC`, không thuộc Builder.
- Dữ liệu OCR/runtime từ một nhãn không trở thành tri thức chuẩn nếu không qua Knowledge Core quality gate.

## Response Rules

Response phân tích chỉ chứa dữ liệu public cần cho app:

- `product_name`
- `age_range`
- `ingredients`
- `additives`
- `nutritions`
- `manufacturer`
- `mfg_date`
- `expiry_date`
- `net_weight`
- `warning`
- `origin`

Không trả các field nội bộ:

- KG contract version.
- Release IDs.
- Provenance nội bộ.
- Source nodes.
- Wikidata detail raw.
- Debug payload.
- Graph payload.
- Internal errors/status.

## Environment Rules

Config lấy từ env:

- AIaaS URL và timeout.
- Neo4j URI/user/password.
- KG contract path/version.
- Wikidata/OpenAI fallback config nếu có.

Không hard-code secret hoặc credential.

## RTK Rules

RTK là công cụ phụ trợ bắt buộc để rút gọn output terminal cho Codex/AI agent. RTK không phải dependency runtime của Builder.

- Luôn luôn prefix lệnh shell bằng `rtk` khi chạy command phục vụ đọc code, tìm kiếm, test, build, lint, log, git hoặc diagnostics.
- Dùng `rtk proxy <cmd>` khi cần output đầy đủ hoặc khi RTK lọc thiếu thông tin cần debug.
- Chỉ được chạy lệnh gốc không qua `rtk` khi RTK lỗi, không hỗ trợ command tương tác/đặc biệt, hoặc cần output thô để debug. Khi fallback, agent phải ghi rõ lý do.

## Testing And Verification

Chạy test:

```bash
rtk python -m pytest -q
```

Chạy service local:

```bash
rtk uvicorn src.app:app --host 0.0.0.0 --port 8002 --reload
```

Khi sửa Builder, kiểm tra:

- Request `/labels/analyze` nhận ảnh/payload ảnh đúng contract.
- Không yêu cầu `s3_key` hoặc `image_ref` để phân tích.
- Gọi AIaaS đúng schema.
- Normalize extraction.
- Link nutrient/additive/ingredient.
- Build response không chứa metadata nội bộ.
- Map lỗi AIaaS, graph và schema thành lỗi có cấu trúc.

## Do Not

- Không chạy model vision/LLM trực tiếp thay cho AIaaS.
- Không đọc ảnh từ S3 trong flow phân tích chuẩn.
- Không nhận `s3_key`/`image_ref` làm input phân tích.
- Không quản lý user token hoặc history.
- Không lưu lịch sử scan vào Builder.
- Không lưu ảnh vào S3/storage.
- Không publish KG contract từ Builder.
- Không trả debug/provenance/source raw cho app.
- Không bỏ qua KG contract khi linking.
