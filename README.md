# QuizScript

DSL mô tả đề trắc nghiệm, biên dịch ra HTML (in ra PDF bằng trình duyệt) kèm file đáp án.
Project môn Principles of Programming Languages, HCMIU.

```
.qz ──parse──▶ Quiz (AST) ──check──▶ list[Diagnostic] ──run──▶ QuizIR ──to_html──▶ out.html + out.key.html
```

## Cài đặt

Cần Python 3.11 trở lên (code chỉ dùng cú pháp của 3.11).

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate      macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python run.py test        # giống lab: chạy toàn bộ pytest
```

Dùng ANTLR **4.9.2**, cùng phiên bản với lab của cô (`C:/antlr/antlr4-4.9.2-complete.jar`), nên ai đã cài
môi trường lab thì dùng tiếp được.

Ba bạn Bảo, Ninh, Dũng **không cần Java**: khi Tú viết xong grammar, parser sinh ra sẽ được commit vào `quizscript/generated/`.

## Chạy

```bash
python main.py examples/01_basic.qz                # ra examples/01_basic.html + 01_basic.key.html
python main.py examples/02_param.qz --seed 42 -o out.html
python main.py examples/01_basic.qz --no-key
python run.py ast examples/01_basic.qz          # in chuỗi AST (khi T3 xong)
```

Lỗi in ra dạng `file:dòng:cột: error E001: nội dung` và thoát mã 1.

## Cấu trúc và người phụ trách

| File | Người | Task | Trạng thái |
|---|---|---|---|
| `quizscript/common.py`, `ast_nodes.py` | Tú | Hợp đồng | ✅ Xong. **Chỉ Tú được sửa** |
| `grammar/QuizScript.g4`, `quizscript/generated/` | Tú | T2, T5 | 🔲 TODO |
| `quizscript/parser.py` | Tú | T3, T6 | 🔲 TODO |
| `quizscript/semantic.py` | Giao Bảo | G1, G4 | 🔲 TODO |
| `quizscript/interpreter.py` | Giao Bảo | G2, G5 | 🔲 TODO |
| `quizscript/codegen_html.py` | Hữu Ninh | N1, N2, N5 | 🔲 TODO |
| `main.py`, `README.md` | Hữu Ninh | N3, N6 | 🔲 TODO (README này chỉ để cả nhóm bắt đầu, N6 viết lại) |
| `examples/`, `tests/`, `docs/` | Đức Dũng | D1–D6 | 🔲 TODO (`01_basic.qz` chỉ là ví dụ trong kế hoạch) |
| `quizscript/optimizer.py` | Đức Dũng | Backup | 🔲 Chỉ làm sau Checkpoint 2 |

Mỗi hàm trong hợp đồng đều `raise NotImplementedError("<mã task>: ...")` và có `TODO(<mã task>)` kèm gợi ý;
tìm phần của mình bằng `grep -rn "TODO(N" quizscript main.py` (đổi `N` thành `T` hoặc `G`).
Phần của Dũng là `examples/`, `tests/`, `docs/` (chưa có TODO) và `optimizer.py` (Backup).
`tests/test_contract.py` và `tests/conftest.py` là của Tú (canh hợp đồng), không phải test của Dũng.

## Phong cách code (theo code mẫu lab của cô)

| Lab (`Sample_Code/`) | QuizScript |
|---|---|
| `Sample.g4`, `E2.g4` | `grammar/QuizScript.g4` |
| `CompiledFiles/` | `quizscript/generated/` |
| `ASTUtils.py`: mỗi node có `accept(v)` gọi `v.visitXxx(self)`, có `__str__` | `ast_nodes.py`: `accept(v, param=None)` gọi `v.visit<TênLớp>(self, param)`, có `__str__` |
| `ASTGeneration.py` | `parser.py`: lớp `ASTGeneration` |
| `CodeRunner.py`: lớp có các hàm `visitXxx` | `interpreter.py`: lớp `CodeRunner`; `semantic.py`: lớp `StaticChecker` |
| `run.py gen` / `run.py test` | `run.py gen` / `run.py test` / `run.py ast <file>` |

Khác lab có chủ đích: `param` dùng để truyền phạm vi biến (semantic) và môi trường (interpreter);
error listener phải **ném** `QuizSyntaxError` thay vì `print` + `exit(1)` để `main.py` và test bắt được;
tên file và 4 hàm `parse / check / run / to_html` giữ nguyên như kế hoạch để prompt trong kế hoạch vẫn đúng.

Code từng module và test bằng **AST / QuizIR dựng tay**, không cần chờ parser. Ví dụ:

```python
from quizscript.ast_nodes import Quiz, Question, Option, Template, Num
from quizscript.common import Pos

p = Pos(1, 1)
quiz = Quiz("Calculus 1", [
    Question(Template(["Đạo hàm của x^{2} là"], p), Num(2, p), [
        Option(Template(["2^x"], p), False, p),
        Option(Template(["2x"], p), True, p),
    ], p),
], p)
```

## Quy tắc làm việc

- Mỗi người chỉ sửa file của mình. Cần sửa file người khác thì nhắn người đó hoặc Tú.
- Nhánh `feature/<tên>-<module>` (vd. `feature/bao-semantic`), commit nhỏ, mở PR vào `main`, Tú merge.
- `main` luôn chạy xanh `pytest`. `tests/test_contract.py` canh hợp đồng: nếu nó đỏ thì code đã đổi tên lớp/trường/chữ ký hàm, hãy sửa code, đừng sửa test.
- Mọi file đọc và ghi dùng `encoding="utf-8"` (đọc `.qz` dùng `"utf-8-sig"` để bỏ qua BOM của Notepad).
- Test dùng seed cố định; interpreter chỉ dùng `random.Random(seed)`.
- Mỗi file ví dụ có dòng đầu `# expect: <MÃ>` (`OK`, `SYNTAX`, `E001`, `W005`, ...).

## Sinh lại parser (chỉ Tú)

Cần Java và file jar giống lab (`C:/antlr/antlr4-4.9.2-complete.jar`; jar để chỗ khác thì đặt biến môi trường `ANTLR_JAR`).

```bash
python run.py gen
```

Phiên bản jar (4.9.2) phải trùng `antlr4-python3-runtime` trong `requirements.txt`; lệch là báo lỗi khó hiểu.
`-Xexact-output-dir` để file sinh ra nằm thẳng trong `generated/` thay vì `generated/grammar/`.
Sinh xong thì commit cả thư mục `quizscript/generated/`.
