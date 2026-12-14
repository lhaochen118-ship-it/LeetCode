# ShortList — Cấu trúc dữ liệu & các mẫu thuật toán LeetCode

Bộ 9 notebook Jupyter (.ipynb) tiếng Việt, mỗi notebook giảng một **Phần** của cẩm nang
*Cấu Trúc Dữ Liệu & Các Mẫu Thuật Toán (Algorithm Patterns) cho Phỏng Vấn LeetCode*
(nguồn: video *Data Structure and Algorithm Patterns for LeetCode Interviews*, kênh freeCodeCamp.org, Sheldon Chai / AlgoMonster).

Viết cho người nhập môn: mỗi phần đi từ **bản chất** → **khuôn mẫu code** → **2 bài LeetCode tiêu biểu có trace từng bước** → lỗi hay gặp → mẹo nhận dạng → bài tập có đáp án. Chi tiết ít gặp được lược bỏ. Mọi notebook đã chạy sẵn kết quả, các test đều PASS.

## Danh sách

| Phần | Chủ đề | Bài LeetCode chính | Notebook |
|---:|---|---|---|
| 1 | Array, String, Set & Big O | 217 Contains Duplicate | [01_cau_truc_du_lieu_nen_tang_va_big_o.ipynb](01_cau_truc_du_lieu_nen_tang_va_big_o.ipynb) |
| 2 | Hashmap (bảng băm) | 1 Two Sum, 242 Valid Anagram | [02_hashmap.ipynb](02_hashmap.ipynb) |
| 3 | Two Pointers (hai con trỏ) | 125 Valid Palindrome, 876 Middle of the Linked List | [03_two_pointers.ipynb](03_two_pointers.ipynb) |
| 4 | Sliding Window (cửa sổ trượt) | Max Sum of Length k, 3 Longest Substring Without Repeating Characters | [04_sliding_window.ipynb](04_sliding_window.ipynb) |
| 5 | Binary Search (tìm kiếm nhị phân) | 704 Binary Search, 153 Find Minimum in Rotated Sorted Array | [05_binary_search.ipynb](05_binary_search.ipynb) |
| 6 | BFS (theo chiều rộng) | 102 Level Order Traversal, 733 Flood Fill | [06_bfs.ipynb](06_bfs.ipynb) |
| 7 | DFS (theo chiều sâu) | 104 Maximum Depth of Binary Tree, 200 Number of Islands | [07_dfs.ipynb](07_dfs.ipynb) |
| 8 | Backtracking (quay lui) | 78 Subsets, 79 Word Search | [08_backtracking.ipynb](08_backtracking.ipynb) |
| 9 | Heap / Priority Queue | 973 K Closest Points, 215 Kth Largest Element | [09_heap_priority_queue.ipynb](09_heap_priority_queue.ipynb) |

Nên học theo thứ tự 1 → 9: các phần sau dùng lại kiến thức phần trước (Set/Dict ở Phần 1–2 dùng trong Sliding Window, BFS, DFS; DFS là nền của Backtracking).

## Bảng nhận diện nhanh (Cheat Sheet)

| Dấu hiệu trong đề | Mẫu nên chọn | Độ phức tạp mục tiêu |
|---|---|---|
| Tra cứu nhanh giá trị đã gặp, đếm tần suất | Hashmap / Set | `O(n)` thời gian, `O(n)` bộ nhớ |
| Mảng đã sắp xếp, tìm cặp số, kiểm tra đối xứng, tìm điểm giữa | Two Pointers | `O(n)` thời gian, `O(1)` bộ nhớ |
| Đoạn con / chuỗi con **liên tiếp** (dài nhất, ngắn nhất, đúng `k` phần tử) | Sliding Window | `O(n)` |
| Mảng đã sắp xếp, mảng xoay, tìm ranh giới điều kiện đơn điệu | Binary Search | `O(log n)` |
| Đường đi ngắn nhất (mọi bước như nhau), duyệt theo từng tầng | BFS (Queue) | `O(V + E)` |
| Duyệt hết nhánh, kiểm tra liên thông, đếm số vùng / đảo | DFS (đệ quy) | `O(V + E)` |
| Liệt kê mọi tổ hợp, hoán vị, tập con, giải đố có ràng buộc | Backtracking | hàm mũ (kèm cắt tỉa) |
| Liên tục lấy phần tử lớn / nhỏ nhất, bài Top K | Heap / Priority Queue | `O(n log k)` hoặc `O(n + k log n)` |

## Giới hạn `n` và độ phức tạp nên nhắm tới

| `n` tối đa | Độ phức tạp chấp nhận được |
|---|---|
| `≤ 20` | `O(2^n)` (Backtracking) |
| `≤ 10^4` | `O(n²)` |
| `≤ 10^5 – 10^6` | `O(n log n)` hoặc `O(n)` |
| rất lớn (`10^9` trở lên) | `O(log n)` hoặc `O(1)` |
