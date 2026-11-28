# PHẦN 3 — DANH SÁCH BÀI TRỌNG ĐIỂM

> Phần 3/5 của lộ trình DSA 7 ngày. Xây trên [Phần 1 – Cơ sở khoa học](01_Co_so_khoa_hoc.md) và
> [Phần 2 – Bản đồ kiến thức](02_Ban_do_kien_thuc.md).
> Mọi bảng trong tài liệu được **sinh tự động** từ file đặc tả `data/scripts/selection_spec.py`, ghép với dữ liệu 3.711 bài, nên
> các cột độ khó, rating, notebook và NeetCode luôn khớp với dữ liệu gốc. Danh sách dạng bảng tính:
> [data/bai_trong_diem.csv](data/bai_trong_diem.csv).

---

## 0. Tóm tắt

- **91 bài chính**, gồm 30 bài neo, 28 bài củng cố (đồng cấu), 11 bài biến thể, 4 bài đối chứng riêng, 9 bài khởi động (Easy,
  dưới 10 phút) và **9 bài Ghép Hard mở đầu**. Thêm vào đó, bài **239** là bài Hard được học như một bài neo. **Mỗi schema đều có
  đủ bài neo và bài đồng cấu.**
- **Cả 91 bài đều đã có notebook** trong repo. 61 bài thuộc NeetCode 150 (35 bài thuộc Blind 75). 30 bài còn lại được chọn có
  chủ đích, hơn một nửa để làm **bài đồng cấu** (mục 1.3).
- **Thời gian ước tính khoảng 49 giờ**, ngày nặng nhất khoảng 7,9 giờ. Có **lộ trình tối thiểu** gồm 71 bài (khoảng 43 giờ) cho
  người học chậm hơn.
- **Ba kho phụ:**
  - **28 bài nhận diện** (chỉ làm ở mức kế hoạch, plan-only), dùng cho bộ trộn buổi chiều;
  - **24 bài tùy chọn**;
  - **16 bài Hard dự bị**. Kho này **không được luyện trước**, để dùng làm đề kiểm tra chuyển giao ở Phần 5.
- **Độ bao phủ:** mọi nhãn kỹ thuật xuất hiện trong 91 bài chính phủ được **93% bài Easy, 88% bài Medium và 70% bài Hard**
  trong số 3.626 bài có nhãn. Con số này tương đương tầng lõi T1 (94% / 89% / 69%, xem Phần 2).

---

## 1. Nguyên tắc chọn bài

### 1.1. Đơn vị chọn là bộ ba, không phải một bài

Theo Phần 1 (mục 3.8), schema hình thành khi **so sánh** các bài cùng bản chất, không phải khi học kỹ một bài. Vì vậy mỗi schema
có:

| Vai trò | Mục đích | Tương ứng với yêu cầu của đề bài |
|---|---|---|
| **Neo** | Bài thể hiện *sạch nhất* khung và bất biến của schema; học theo chu trình 6 bước (Phần 1, mục 6.3) | Bài học kiến thức mới |
| **Củng cố (đồng cấu)** | Bề ngoài khác, bản chất giống. Giải xong viết 2–3 câu "hai bài giống nhau ở…" | Bài tương tự giúp củng cố |
| **Biến thể / Đối chứng** | Biến thể mở rộng điều kiện áp dụng; đối chứng trông giống nhưng phải giải khác, dạy *ranh giới* | Bài biến thể giúp mở rộng |
| **Ghép** | Kết hợp 2–3 schema đã qua cổng có độ trễ | Bài nâng cao kết hợp nhiều kỹ thuật |
| *Khởi động* | Bài Easy dưới 10 phút để làm quen API hoặc công thức trước bài neo | — |

### 1.2. Sáu tiêu chí chọn

1. **Đại diện sạch.** Bài neo phải phơi bày rõ khung và bất biến, ít chi tiết gây nhiễu. Ví dụ chọn 34 thay vì 704 cho tìm kiếm
   nhị phân, vì 34 buộc phải xử lý cả hai biên.
2. **Đồng cấu thật.** Bài củng cố phải *khác bề ngoài*. Ví dụ 740 Delete and Earn thực chất là House Robber "ẩn"; 547 là đếm
   thành phần trên ma trận kề thay vì trên lưới.
3. **Đối chứng có giá trị nhận diện.** Mỗi bài đối chứng gắn với một câu hỏi phân biệt trong 16 cặp dễ nhầm của Phần 2 (mục 8).
4. **Không trùng lặp.** Mỗi bài phải thêm *ít nhất một ý mới* so với các bài trước. Ý mới đó được ghi ở cột "Điểm mới / vì sao
   chọn". Bài không thêm ý mới bị loại hoặc chuyển xuống kho nhận diện.
5. **Có notebook trong repo**, để dùng làm lời giải mẫu (91/91 bài).
6. **Vừa ngân sách và tăng dần độ khó.** Bài được xếp theo thứ tự phụ thuộc của Phần 2; Hard chỉ xuất hiện khi các schema thành
   phần đã vững.

### 1.3. Đối chiếu với đồng thuận cộng đồng (NeetCode 150)

61/91 bài chính thuộc NeetCode 150, nghĩa là phần lõi trùng với lựa chọn của cộng đồng (danh sách lấy từ file `.problemSiteData.json` của [neetcode-gh/leetcode](https://github.com/neetcode-gh/leetcode), lưu ở `data/neetcode150_blind75.csv`). 30 bài ngoài danh sách đó được chọn vì
những lý do *mà một danh sách theo chủ đề không có*:

| Lý do | Bài |
|---|---|
| **Bài đồng cấu** (NeetCode xếp bài theo chủ đề nhưng không cố ý tạo cặp đồng cấu) | 525, 1004, 452, 1011, 735, 901, 1438, 1268, 547, 2115, 990, 1631, 740, 279, 1048, 714 |
| **Bài neo dạy rõ hơn** | 560 (prefix sum + băm), 34 (hai biên của tìm kiếm nhị phân), 509 (cầu nối đệ quy → QHĐ) |
| **Đối chứng** | 377 (đếm hoán vị ↔ 518, 39), 646 (tham lam cũng đúng ↔ LIS), 122 (tham lam đủ ↔ máy trạng thái) |
| **Biến thể mở đường cho Hard** | 209 (cửa sổ ngắn nhất), 907 (đóng góp → 84) |
| **Ghép theo cặp kỹ thuật phổ biến nhất của Hard mở đầu** | 630 (Greedy + Sorting + Heap), 410 (Binary Search + Greedy / DP) |
| **Khởi động** | 383, 303, 283, 64 |

### 1.4. Quá trình cắt giảm

Bản nháp đầu có **110 bài, khoảng 59 giờ**, vượt ngân sách và ngày 6 lên tới 11,4 giờ. Bài được cắt theo ba quy tắc:

- **Biến thể không mở ra kỹ năng cần cho Hard** chuyển xuống *tùy chọn* (ví dụ 128, 33, 150, 721, 787, 236) hoặc *kho nhận diện*
  (ví dụ 1552, 1094, 516, 338).
- **Bài Ghép chỉ dùng một schema** chuyển sang *kho dự bị* để làm đề kiểm tra (23, 295, 115…). Ghép Medium (146, 1584) chuyển
  sang tùy chọn.
- **Cân tải theo ngày:** S28 (QHĐ máy trạng thái) chuyển sang sáng ngày 7, các bài Ghép được dàn đều từ ngày 2 đến ngày 7.

- **Giữ nguyên tắc bộ ba:** sau khi cắt, năm schema (S14, S15, S16, S25, S27) bị mất bài đồng cấu. Bài đồng cấu được khôi phục
  cho cả năm (199, 230, 1268, 279, 1048). Phần thời gian thêm vào được bù bằng cách chuyển 1448 từ "bài neo thứ hai" thành bài đối
  chứng của 543, và chuyển 236, 235 sang tùy chọn.

Kết quả: **91 bài, khoảng 49 giờ**.

---

## 2. Cách đọc và dùng danh sách

- **Thứ tự:** làm theo *Bảng tổng* (mục 3). Trong mỗi schema, theo chu trình của Phần 1: neo (bước 1–3) → củng cố (bước 4) →
  biến thể / đối chứng (bước 5).
- **Bài dùng chung:** một bài đối chứng có thể xuất hiện ở hai schema. Bài đó được *giải* ở schema ghi trong bảng tổng; ở schema
  kia nó được dùng lại trong bộ trộn để so sánh.
- **Giới hạn thời gian** trước khi lên thang gợi ý (Phần 1, mục 3.12): Easy 15 phút, Medium 25–30 phút, Hard 45 phút.
- **Notebook** (cột ✓) là lời giải mẫu. Luôn *thử trước* rồi mới mở. Không bao giờ "ôn" bằng cách đọc lại (Phần 1, mục 6.9).
- **Ước tính thời gian** dùng trong thống kê:
  - bài neo: Easy 30′ · Medium 50′ · Hard 70′ (gồm thử trước, học lời giải mẫu, viết lại);
  - bài khác: Easy 12′ · Medium 25′ · Hard 45′;
  - Ghép Hard: 50′;
  - khởi động: 8′.
- **Tổng thời gian mỗi ngày:** bài chính (6–8 giờ, mục 9) + Khối R và Khối 6 (ôn truy xuất, hàng đợi học lại, phản tư; khoảng
  1,75 giờ). Tổng khoảng 8,5–9 giờ, sát khung của Phần 1 (mục 6.4). Phần 4 sẽ chốt giờ cụ thể.
- **Lộ trình tối thiểu** (khi bị chậm so với kế hoạch): chỉ làm neo + củng cố + đối chứng + Ghép, bỏ khởi động và biến thể. Khoảng
  43 giờ.

---

## 3. Bảng tổng: thứ tự học

{{MASTER}}

---

## 4. Chi tiết theo schema

Mỗi schema gồm thẻ bài neo (dạng, lý do chọn, tiên quyết, vai trò) và bảng ôn luyện:
- **Củng cố** = bài tương tự;
- **Biến thể / Đối chứng** = mở rộng và ranh giới áp dụng;
- **Nâng cao** = bài Ghép, hoặc bài trong kho dự bị dùng để kiểm tra;
- **Nhận diện** và **Tùy chọn** là các kho phụ.

{{SCHEMAS}}

---

## 5. Bài Ghép — Hard mở đầu

9 bài Ghép được chọn để phủ các **cặp kỹ thuật hay gặp nhất trong Hard mở đầu** (Phần 2, mục 2.4). Cụ thể: Greedy + Sorting +
Heap (630), Sliding Window + Hash (76), Monotonic Stack (84, 42), DFS + Tree (124), Trie + Backtracking (212), BFS + Graph
(127), Binary Search + Greedy / DP (410), Graph + Topological Sort / Memoization (329). Cùng với bài neo Hard 239 (Monotonic Queue +
Sliding Window), tổng cộng có 10 bài Hard được luyện.

{{GHEP}}

**Quy tắc giao bài Ghép:**
1. Chỉ giao khi **mọi schema thành phần đã qua cổng có độ trễ** (sáng hôm sau ngày học). Cột "Ngày" ở bảng trên đã tính điều này.
2. Trước khi code, viết ra **"bài này ghép những schema nào, vì sao"**. Đây là bài tập nhận diện ở mức cao nhất.
3. Với bài có nhiều cách giải (42, 410, 329), giải **ít nhất hai cách** và so sánh chi phí. Đây là cách luyện so sánh trên cùng
   một bài.

---

## 6. Kho nhận diện (plan-only)

Đây là các bài **chưa từng gặp**, dùng trong bộ trộn buổi chiều (Phần 1, Khối 5). Mỗi bài chỉ làm 3–5 phút:
1. đọc đề;
2. viết tên schema, ý tưởng chính và độ phức tạp, *không code*;
3. đối chiếu với cột "Schema đúng".

Mục đích là nhân số lượt luyện *nhận diện* với chi phí thấp (Phần 1, mục 6.6). Khi tạo bộ trộn, **che cột schema**, và trộn các
bài thuộc cặp dễ nhầm với nhau. Một bài chỉ được đưa vào bộ trộn từ ngày ghi ở cột "Từ ngày", tức là sau khi đã học schema của nó.

{{NBD}}

---

## 7. Bài tùy chọn

Chỉ làm khi **mọi bài chính trong ngày đã qua cổng**, hoặc trong tuần duy trì sau 7 ngày. Mỗi bài đều có ý riêng nhưng không bắt
buộc để đạt mục tiêu Hard mở đầu.

{{TC}}

---

## 8. Kho Hard dự bị (đề kiểm tra, không luyện trước)

Các bài dưới đây **không được mở đề, không đọc notebook** trong 7 ngày học. Phần 5 sẽ dùng chúng làm:
- đề thi thử ngày 7;
- bài kiểm tra chuyển giao ở ngày 14 và ngày 30.

Đây là cách duy nhất để biết người học *thật sự* giải được bài mới, hay chỉ nhớ lời giải đã luyện. 5 bài cuối chưa có notebook;
có thể dùng nếu repo bổ sung notebook sau này, hoặc dùng làm bài thử thách tự chấm bằng LeetCode.

{{RESERVE}}

---

## 9. Thống kê và kiểm tra độ bao phủ

{{STATS}}

**Giải thích các nhãn T1 không xuất hiện trong bài chính:**
- Phần lớn là **nhãn chỉ cách cài đặt** mà người học dùng qua thư viện Python: Sort, Timsort, Bubble/Counting/Radix Sort, Heap,
  Hash Function.
- Một số nhãn **đã được phủ ở kho phụ**:
  - Bucket Sort: 347 (nhận diện);
  - Floyd Cycle Detection: 142 (tùy chọn);
  - Doubly-Linked List: 146 (tùy chọn);
  - Lowest Common Ancestor: 236 (tùy chọn), 235 (tùy chọn);
  - Bipartite Graph: BFS tô hai màu, học như một biến thể của S19;
  - Kosaraju / Tarjan: chỉ là nhãn thay thế cho tô-pô ở 802 (tùy chọn).
- Merge Sort (chia để trị) được nhắc trong S12 qua cách trộn k danh sách (23, kho dự bị). Boyer-Moore Voting và Newton's Method là
  mẹo đơn lẻ.

**Độ khó tăng dần theo ngày:** ngày 1–2 chủ yếu Easy/Medium rating thấp; Hard đầu tiên (239 neo, 76 Ghép) xuất hiện từ ngày 2–3;
ngày 7 dồn các bài Ghép nhiều kỹ thuật nhất (127, 212, 329, 410, 630).

---

## 10. Thay đổi so với Phần 2

| Nội dung | Phần 2 | Phần 3 |
|---|---|---|
| S28 (QHĐ máy trạng thái) | Ngày 6 | **Sáng ngày 7**. Cùng với các cắt giảm khác, ngày 6 giảm từ 11,4 giờ (bản nháp) xuống khoảng 7,8 giờ |
| Danh sách Ghép | 18 mẫu ghép ứng viên | **9 bài Ghép luyện tập** + 16 bài Hard dự bị để kiểm tra |
| Kruskal (1584), LRU (146) | Bài Ghép Medium | Tùy chọn |
| Cặp đối chứng tham lam ↔ QHĐ | 55 ↔ 322 | **435 ↔ 322** và **646 ↔ 300** (55 nằm trong 45, tùy chọn) |
| Ước tính giờ cho bài | 38,25 giờ (schema) + khoảng 8 giờ (Ghép) | Khoảng 49 giờ cho 91 bài, cùng mức |

---

## 11. Đầu vào cho Phần 4 và Phần 5

- **Phần 4 (lịch 7 ngày):** xếp bảng tổng (mục 3) vào các khối của ngày (Phần 1, mục 6.4). Đặt bài neo và bài củng cố vào Khối
  1–3, biến thể và drill vào Khối 4, kho nhận diện và một bài Ghép vào Khối 5, hàng đợi học lại vào Khối 6. Phân bổ theo ngày đã
  có ở mục 9.
- **Phần 5 (ôn tập và kiểm tra):**
  - dùng kho Hard dự bị (mục 8) làm đề chuyển giao;
  - dùng kho nhận diện (mục 6) làm bài kiểm tra plan-only;
  - dùng các cặp đối chứng làm đề trộn;
  - lịch ôn N14 và N30 dùng lại bài neo và bài củng cố.

---

## 12. Tái tạo

```bash
python3 -I LO_TRINH_DSA_7_NGAY/data/scripts/render_part3.py
```

```bash
python3 -I LO_TRINH_DSA_7_NGAY/data/scripts/assemble_part3.py
```

Muốn đổi bài: sửa `selection_spec.py` rồi chạy lại hai lệnh trên. Các bảng, thống kê và file CSV sẽ cập nhật theo.
