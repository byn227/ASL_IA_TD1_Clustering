# TD2 - Règles d'association (Apriori)

NGUYEN Dinh Huy, NGUYEN Vinh Tri

Đề bài: [`td-assocrules.pdf`](td-assocrules.pdf)

> README này dùng để phân công nội bộ. Trước khi nộp sẽ thay bằng README tiếng Pháp
> (hướng dẫn cài đặt + chạy), giống `TD1/README.md`.

## Tổng quan đề

| Phần | Nội dung | Phụ thuộc |
|---|---|---|
| S1 | Hàm *Frequent Itemset Generation* với 3 cách sinh ứng viên (Brute-force, F(k-1)×F1, F(k-1)×F(k-1)), `verbose` đánh dấu F/I/N; test Bread/Milk + dataset (a), (b) | — |
| S2.1 | Bộ sinh transaction giả lập | — |
| S2.2 | Benchmark 3 cách, ≥ 2 hình | S1, S2.1 |
| S3.1–3.2 | MLxtend `apriori` + Spark MLlib `FPGrowth` trên Bread/Milk | — |
| S3.3 | Benchmark F(k-1)×F(k-1) vs MLxtend vs Spark | S1, S2.1, S3.1–3.2 |

## Interface chung (đã chốt)

```python
# apriori.py
def frequent_itemsets(transactions, minsup, method, verbose=False) -> dict[frozenset, int]
#   method ∈ {"bruteforce", "fk1_f1", "fk1_fk1"}
#   trả về {itemset (frozenset): support count}

# generator.py
def generate_transactions(n_transactions, n_items, width=(5, 20), seed=None) -> list[list[str]]
#   item tên "p0", "p1", ...; mỗi transaction có từ width[0] đến width[1] item khác nhau
```

## Phân công

### Người A — NGUYEN Vinh Tri: thuật toán (S1 + S2.2)

- [x] `apriori.py`: 3 cách sinh ứng viên, tỉa theo nguyên lý Apriori, đếm support, in verbose
- [x] `section1_tests.py`: so output với đề (Bread/Milk) → **3 cách đều giống hệt đề**; chạy dataset (a) và (b)
- [x] `section2_benchmark.py`: 3 hình `figures/s2_*.png` (~1 phút)
- [x] Phần S1 + S2 trong báo cáo (`rapport/section1.tex`, `rapport/section2.tex`, đã thử biên dịch với preamble TD1)

### Người B — NGUYEN Dinh Huy: công cụ & thư viện (S2.1 + S3)

- [ ] `generator.py` (S2.1) — **A đã viết tạm để chạy S2.2, B review + viết đoạn S2.1 trong `section2.tex` (có TODO)**.
  Có thêm tham số tùy chọn `skew` (popularity kiểu Zipf, mặc định 0 = uniform): với dữ liệu uniform,
  Brute-force không bao giờ chậm hơn rõ rệt nên không vẽ được hình "Brute-force chậm".
- [ ] Môi trường: venv, `mlxtend`, `pyspark`, **Java** (máy Windows hiện chưa có Java → nên dùng WSL/Linux)
- [ ] `section3_verif.py`: MLxtend + Spark trên Bread/Milk, so với kết quả mong đợi trong đề
- [ ] `section3_benchmark.py`: hình `figures/s3_*.png`, tìm 1 kịch bản mình nhanh hơn Spark và 1 kịch bản ngược lại
- [ ] Phần S3 trong báo cáo, khung `rapport/rapport.tex` (dùng lại mẫu TD1, `\input{section1}`…)
- [ ] README tiếng Pháp, đóng gói `NGUYEN-Dinh-Huy_NGUYEN-Vinh-Tri.zip`

## Lưu ý kỹ thuật

- **F(k-1)×F1**: để ra đúng output của đề, ghép mỗi tập F(k-1) với **mọi** item phổ biến
  chưa có trong tập (rồi bỏ trùng), không chỉ item lớn hơn item cuối.
- **Thứ tự in verbose**: trong mỗi cấp, các dòng N in trước, rồi các dòng đã đếm;
  mỗi nhóm sắp theo thứ tự từ điển.
- **Brute-force và RAM**: C(n, k) tăng rất nhanh (C(100,5) ≈ 75 triệu). `apriori.py` sinh tổ hợp
  lười nên RAM không bùng nữa, nhưng **thời gian** vẫn bùng → đừng chạy Brute-force với nhiều item
  + minsup thấp/skew cao. `section2_benchmark.py` có chốt chặn (> 2 triệu tổ hợp thì dừng).
- **S3.3**: dùng `frequent_itemsets(T, minsup, "fk1_fk1")`. Cấu hình `n_items=100, width=(5,15),
  skew=0.5, minsup=0.1` chạy ~0,03–0,1 s với 1000–3000 transaction → nhiều khả năng nhanh hơn Spark;
  để Spark thắng thì tăng số ứng viên (minsup thấp hơn, transaction dài hơn).
- **Spark** mất ~1 s khởi động JVM → nhanh hơn code tự viết chỉ khi có nhiều ứng viên
  (minsup thấp, nhiều item/transaction).
- Code phải chạy được trên Unix; báo cáo PDF viết bằng LaTeX hoặc Markdown (cấm Word).

## Cấu trúc thư mục

```
TD2/
├── apriori.py              # A
├── section1_tests.py       # A
├── generator.py            # B (A viết tạm)
├── section2_benchmark.py   # A
├── section3_verif.py       # B
├── section3_benchmark.py   # B
├── figures/                # s2_*.png (A), s3_*.png (B)
├── rapport/                # section1.tex, section2.tex (A), rapport.tex + section3.tex (B)
└── requirements.txt
```
