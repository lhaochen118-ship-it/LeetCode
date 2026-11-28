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

| STT | Ngày | Schema | Vai trò | Bài | Độ khó · rating | Notebook | NeetCode |
|---|---|---|---|---|---|---|---|
| 1 | 1 | N1 | Neo | [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | [✓](../DSA/Easy/0217_contains_duplicate.ipynb) | NC150 · B75 |
| 2 | 1 | S01 | Khởi động | [383. Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | [✓](../DSA/Easy/0383_ransom_note.ipynb) |  |
| 3 | 1 | S01 | Neo | [1. Two Sum](https://leetcode.com/problems/two-sum/) | Easy | [✓](../DSA/Easy/0001_two_sum.ipynb) | NC150 · B75 |
| 4 | 1 | S01 | Củng cố | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | [✓](../DSA/Medium/0049_group_anagrams.ipynb) | NC150 · B75 |
| 5 | 1 | S02 | Khởi động | [303. Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Easy | [✓](../DSA/Easy/0303_range_sum_query_immutable.ipynb) |  |
| 6 | 1 | S02 | Neo | [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | [✓](../DSA/Medium/0560_subarray_sum_equals_k.ipynb) |  |
| 7 | 1 | S02 | Củng cố | [525. Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | [✓](../DSA/Medium/0525_contiguous_array.ipynb) |  |
| 8 | 1 | S03 | Khởi động | [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | [✓](../DSA/Easy/0283_move_zeroes.ipynb) |  |
| 9 | 1 | S03 | Neo | [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | [✓](../DSA/Medium/0167_two_sum_ii_input_array_is_sorted.ipynb) | NC150 |
| 10 | 1 | S03 | Củng cố | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | [✓](../DSA/Medium/0011_container_with_most_water.ipynb) | NC150 · B75 |
| 11 | 1 | S03 | Biến thể | [15. 3Sum](https://leetcode.com/problems/3sum/) | Medium | [✓](../DSA/Medium/0015_3sum.ipynb) | NC150 · B75 |
| 12 | 1 | S04 | Neo | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | [✓](../DSA/Medium/0003_longest_substring_without_repeating_characters.ipynb) | NC150 · B75 |
| 13 | 1 | S04 | Củng cố | [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium · 1655 | [✓](../DSA/Medium/1004_max_consecutive_ones_iii.ipynb) |  |
| 14 | 1 | S04 | Biến thể | [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | [✓](../DSA/Medium/0209_minimum_size_subarray_sum.ipynb) |  |
| 15 | 2 | S05 | Neo | [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | [✓](../DSA/Medium/0056_merge_intervals.ipynb) | NC150 · B75 |
| 16 | 2 | S05 | Củng cố | [57. Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | [✓](../DSA/Medium/0057_insert_interval.ipynb) | NC150 · B75 |
| 17 | 2 | S23 | Neo | [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | [✓](../DSA/Medium/0435_non_overlapping_intervals.ipynb) | NC150 · B75 |
| 18 | 2 | S23 | Củng cố | [452. Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | [✓](../DSA/Medium/0452_minimum_number_of_arrows_to_burst_balloons.ipynb) |  |
| 19 | 2 | S06 | Khởi động | [704. Binary Search](https://leetcode.com/problems/binary-search/) | Easy | [✓](../DSA/Easy/0704_binary_search.ipynb) | NC150 |
| 20 | 2 | S06 | Neo | [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | [✓](../DSA/Medium/0034_find_first_and_last_position_of_element_in_sorted_array.ipynb) |  |
| 21 | 2 | S06 | Củng cố | [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | [✓](../DSA/Medium/0153_find_minimum_in_rotated_sorted_array.ipynb) | NC150 · B75 |
| 22 | 2 | S07 | Neo | [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | [✓](../DSA/Medium/0875_koko_eating_bananas.ipynb) | NC150 |
| 23 | 2 | S07 | Củng cố | [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium · 1725 | [✓](../DSA/Medium/1011_capacity_to_ship_packages_within_d_days.ipynb) |  |
| 24 | 2 | S08 | Neo | [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | [✓](../DSA/Easy/0020_valid_parentheses.ipynb) | NC150 · B75 |
| 25 | 2 | S08 | Củng cố | [735. Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium | [✓](../DSA/Medium/0735_asteroid_collision.ipynb) |  |
| 26 | 2 | Ghép | Ghép | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | [✓](../DSA/Hard/0076_minimum_window_substring.ipynb) | NC150 · B75 |
| 27 | 3 | S09 | Neo | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | [✓](../DSA/Medium/0739_daily_temperatures.ipynb) | NC150 |
| 28 | 3 | S09 | Củng cố | [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium | [✓](../DSA/Medium/0901_online_stock_span.ipynb) |  |
| 29 | 3 | S09 | Biến thể | [907. Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Medium | [✓](../DSA/Medium/0907_sum_of_subarray_minimums.ipynb) |  |
| 30 | 3 | S10 | Neo | [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | [✓](../DSA/Hard/0239_sliding_window_maximum.ipynb) | NC150 |
| 31 | 3 | S10 | Củng cố | [1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | Medium · 1672 | [✓](../DSA/Medium/1438_longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit.ipynb) |  |
| 32 | 3 | S11 | Neo | [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | [✓](../DSA/Easy/0206_reverse_linked_list.ipynb) | NC150 · B75 |
| 33 | 3 | S11 | Củng cố | [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | [✓](../DSA/Easy/0021_merge_two_sorted_lists.ipynb) | NC150 · B75 |
| 34 | 3 | S12 | Khởi động | [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy · 1172 | [✓](../DSA/Easy/1046_last_stone_weight.ipynb) | NC150 |
| 35 | 3 | S12 | Neo | [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | [✓](../DSA/Medium/0215_kth_largest_element_in_an_array.ipynb) | NC150 |
| 36 | 3 | S12 | Củng cố | [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | [✓](../DSA/Medium/0973_k_closest_points_to_origin.ipynb) | NC150 |
| 37 | 3 | S18 | Neo | [136. Single Number](https://leetcode.com/problems/single-number/) | Easy | [✓](../DSA/Easy/0136_single_number.ipynb) | NC150 |
| 38 | 3 | S18 | Củng cố | [268. Missing Number](https://leetcode.com/problems/missing-number/) | Easy | [✓](../DSA/Easy/0268_missing_number.ipynb) | NC150 · B75 |
| 39 | 3 | Ghép | Ghép | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | [✓](../DSA/Hard/0042_trapping_rain_water.ipynb) | NC150 |
| 40 | 4 | N3 | Neo | [509. Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy | [✓](../DSA/Easy/0509_fibonacci_number.ipynb) |  |
| 41 | 4 | S13 | Khởi động | [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | [✓](../DSA/Easy/0104_maximum_depth_of_binary_tree.ipynb) | NC150 · B75 |
| 42 | 4 | S13 | Neo | [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | [✓](../DSA/Easy/0543_diameter_of_binary_tree.ipynb) | NC150 |
| 43 | 4 | S13 | Củng cố | [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | [✓](../DSA/Easy/0110_balanced_binary_tree.ipynb) | NC150 |
| 44 | 4 | S13 | Đối chứng | [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium · 1360 | [✓](../DSA/Medium/1448_count_good_nodes_in_binary_tree.ipynb) | NC150 |
| 45 | 4 | S14 | Neo | [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | [✓](../DSA/Medium/0102_binary_tree_level_order_traversal.ipynb) | NC150 · B75 |
| 46 | 4 | S14 | Củng cố | [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | [✓](../DSA/Medium/0199_binary_tree_right_side_view.ipynb) | NC150 |
| 47 | 4 | S15 | Neo | [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | [✓](../DSA/Medium/0098_validate_binary_search_tree.ipynb) | NC150 · B75 |
| 48 | 4 | S15 | Củng cố | [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | [✓](../DSA/Medium/0230_kth_smallest_element_in_a_bst.ipynb) | NC150 · B75 |
| 49 | 4 | S17 | Neo | [78. Subsets](https://leetcode.com/problems/subsets/) | Medium | [✓](../DSA/Medium/0078_subsets.ipynb) | NC150 |
| 50 | 4 | S17 | Củng cố | [39. Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | [✓](../DSA/Medium/0039_combination_sum.ipynb) | NC150 · B75 |
| 51 | 4 | S17 | Biến thể | [46. Permutations](https://leetcode.com/problems/permutations/) | Medium | [✓](../DSA/Medium/0046_permutations.ipynb) | NC150 |
| 52 | 4 | S17 | Biến thể | [79. Word Search](https://leetcode.com/problems/word-search/) | Medium | [✓](../DSA/Medium/0079_word_search.ipynb) | NC150 · B75 |
| 53 | 4 | Ghép | Ghép | [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | [✓](../DSA/Hard/0084_largest_rectangle_in_histogram.ipynb) | NC150 |
| 54 | 5 | S16 | Neo | [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | [✓](../DSA/Medium/0208_implement_trie_prefix_tree.ipynb) | NC150 · B75 |
| 55 | 5 | S16 | Củng cố | [1268. Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium · 1573 | [✓](../DSA/Medium/1268_search_suggestions_system.ipynb) |  |
| 56 | 5 | S16 | Biến thể | [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | [✓](../DSA/Medium/0211_design_add_and_search_words_data_structure.ipynb) | NC150 · B75 |
| 57 | 5 | S19 | Neo | [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | [✓](../DSA/Medium/0200_number_of_islands.ipynb) | NC150 · B75 |
| 58 | 5 | S19 | Củng cố | [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | [✓](../DSA/Medium/0547_number_of_provinces.ipynb) |  |
| 59 | 5 | S19 | Biến thể | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | [✓](../DSA/Medium/0994_rotting_oranges.ipynb) | NC150 |
| 60 | 5 | S20 | Neo | [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | [✓](../DSA/Medium/0207_course_schedule.ipynb) | NC150 · B75 |
| 61 | 5 | S20 | Củng cố | [2115. Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | Medium · 1678 | [✓](../DSA/Medium/2115_find_all_possible_recipes_from_given_supplies.ipynb) |  |
| 62 | 5 | S21 | Neo | [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | [✓](../DSA/Medium/0684_redundant_connection.ipynb) | NC150 |
| 63 | 5 | S21 | Củng cố | [990. Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | Medium | [✓](../DSA/Medium/0990_satisfiability_of_equality_equations.ipynb) |  |
| 64 | 5 | S22 | Neo | [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | [✓](../DSA/Medium/0743_network_delay_time.ipynb) | NC150 |
| 65 | 5 | S22 | Củng cố | [1631. Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium · 1947 | [✓](../DSA/Medium/1631_path_with_minimum_effort.ipynb) |  |
| 66 | 5 | Ghép | Ghép | [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | [✓](../DSA/Hard/0124_binary_tree_maximum_path_sum.ipynb) | NC150 · B75 |
| 67 | 6 | S24 | Khởi động | [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | [✓](../DSA/Easy/0070_climbing_stairs.ipynb) | NC150 · B75 |
| 68 | 6 | S24 | Neo | [198. House Robber](https://leetcode.com/problems/house-robber/) | Medium | [✓](../DSA/Medium/0198_house_robber.ipynb) | NC150 · B75 |
| 69 | 6 | S24 | Củng cố | [740. Delete and Earn](https://leetcode.com/problems/delete-and-earn/) | Medium | [✓](../DSA/Medium/0740_delete_and_earn.ipynb) |  |
| 70 | 6 | S24 | Biến thể | [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | [✓](../DSA/Medium/0053_maximum_subarray.ipynb) | NC150 · B75 |
| 71 | 6 | S24 | Biến thể | [139. Word Break](https://leetcode.com/problems/word-break/) | Medium | [✓](../DSA/Medium/0139_word_break.ipynb) | NC150 · B75 |
| 72 | 6 | S25 | Neo | [322. Coin Change](https://leetcode.com/problems/coin-change/) | Medium | [✓](../DSA/Medium/0322_coin_change.ipynb) | NC150 · B75 |
| 73 | 6 | S25 | Củng cố | [279. Perfect Squares](https://leetcode.com/problems/perfect-squares/) | Medium | [✓](../DSA/Medium/0279_perfect_squares.ipynb) |  |
| 74 | 6 | S25 | Biến thể | [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | [✓](../DSA/Medium/0416_partition_equal_subset_sum.ipynb) | NC150 |
| 75 | 6 | S25 | Biến thể | [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | [✓](../DSA/Medium/0518_coin_change_ii.ipynb) | NC150 |
| 76 | 6 | S25 | Đối chứng | [377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) | Medium | [✓](../DSA/Medium/0377_combination_sum_iv.ipynb) |  |
| 77 | 6 | S26 | Khởi động | [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | [✓](../DSA/Medium/0064_minimum_path_sum.ipynb) |  |
| 78 | 6 | S26 | Neo | [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | [✓](../DSA/Medium/1143_longest_common_subsequence.ipynb) | NC150 · B75 |
| 79 | 6 | S26 | Củng cố | [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | [✓](../DSA/Medium/0072_edit_distance.ipynb) | NC150 |
| 80 | 6 | S27 | Neo | [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | [✓](../DSA/Medium/0300_longest_increasing_subsequence.ipynb) | NC150 · B75 |
| 81 | 6 | S27 | Củng cố | [1048. Longest String Chain](https://leetcode.com/problems/longest-string-chain/) | Medium · 1599 | [✓](../DSA/Medium/1048_longest_string_chain.ipynb) |  |
| 82 | 6 | S27 | Đối chứng | [646. Maximum Length of Pair Chain](https://leetcode.com/problems/maximum-length-of-pair-chain/) | Medium | [✓](../DSA/Medium/0646_maximum_length_of_pair_chain.ipynb) |  |
| 83 | 7 | S28 | Khởi động | [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | [✓](../DSA/Easy/0121_best_time_to_buy_and_sell_stock.ipynb) | NC150 · B75 |
| 84 | 7 | S28 | Neo | [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Medium | [✓](../DSA/Medium/0309_best_time_to_buy_and_sell_stock_with_cooldown.ipynb) | NC150 |
| 85 | 7 | S28 | Củng cố | [714. Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | Medium | [✓](../DSA/Medium/0714_best_time_to_buy_and_sell_stock_with_transaction_fee.ipynb) |  |
| 86 | 7 | S28 | Đối chứng | [122. Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Medium | [✓](../DSA/Medium/0122_best_time_to_buy_and_sell_stock_ii.ipynb) |  |
| 87 | 7 | Ghép | Ghép | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | [✓](../DSA/Hard/0127_word_ladder.ipynb) | NC150 |
| 88 | 7 | Ghép | Ghép | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | [✓](../DSA/Hard/0212_word_search_ii.ipynb) | NC150 · B75 |
| 89 | 7 | Ghép | Ghép | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard | [✓](../DSA/Hard/0329_longest_increasing_path_in_a_matrix.ipynb) | NC150 |
| 90 | 7 | Ghép | Ghép | [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Hard | [✓](../DSA/Hard/0410_split_array_largest_sum.ipynb) |  |
| 91 | 7 | Ghép | Ghép | [630. Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) | Hard | [✓](../DSA/Hard/0630_course_schedule_iii.ipynb) |  |

---

## 4. Chi tiết theo schema

Mỗi schema gồm thẻ bài neo (dạng, lý do chọn, tiên quyết, vai trò) và bảng ôn luyện:
- **Củng cố** = bài tương tự;
- **Biến thể / Đối chứng** = mở rộng và ranh giới áp dụng;
- **Nâng cao** = bài Ghép, hoặc bài trong kho dự bị dùng để kiểm tra;
- **Nhận diện** và **Tùy chọn** là các kho phụ.

### N1 · Độ phức tạp và đọc ràng buộc

*Ngày 1 · Tiên quyết của schema: Python cơ bản*

**Bài neo: [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)** — Easy · notebook [✓](../DSA/Easy/0217_contains_duplicate.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Độ phức tạp thuật toán; cùng bài toán, ba mức O(n²) → O(n log n) → O(n)
- **Lý do chọn:** Một bài Easy đủ để so sánh ba lời giải (hai vòng lặp, sắp xếp, set) và tập đọc ràng buộc n ≤ 10⁵ để loại O(n²). Là cửa vào tự nhiên cho S01.
- **Kiến thức tiên quyết:** Vòng lặp, list, set trong Python
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

### S01 · Bảng băm: phần bù, đếm, gom nhóm

*Ngày 1 · Tiên quyết của schema: N1, N2*

**Bài neo: [1. Two Sum](https://leetcode.com/problems/two-sum/)** — Easy · notebook [✓](../DSA/Easy/0001_two_sum.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Bảng băm, tra phần bù target − x khi duyệt
- **Lý do chọn:** Bài nhỏ nhất thể hiện trọn ý 'đổi bộ nhớ lấy thời gian': O(n²) → O(n) bằng câu hỏi 'phần bù đã thấy chưa?'. Là gốc của cả họ bài 'đếm cặp', và S02 (prefix + băm) mọc ra từ đây.
- **Kiến thức tiên quyết:** N1; dict
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [383. Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | [✓](../DSA/Easy/0383_ransom_note.ipynb) | Đếm tần suất bằng Counter: kỹ năng con 'đếm' của bảng băm. |
| Củng cố (đồng cấu) | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | [✓](../DSA/Medium/0049_group_anagrams.ipynb) | Khóa là *dạng chuẩn hóa* (chuỗi đã sắp xếp hoặc tuple đếm 26 chữ cái). Cùng ý 'băm để gom' nhưng bề ngoài khác hẳn. |
| Đối chứng (ranh giới) | [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) *(dùng chung, xem S03)* | Medium | [✓](../DSA/Medium/0167_two_sum_ii_input_array_is_sorted.ipynb) | Mảng đã sắp xếp + yêu cầu bộ nhớ O(1) thì dùng hai con trỏ, không dùng băm. |
| Nhận diện (plan-only) | [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | [✓](../DSA/Medium/0036_valid_sudoku.ipynb) | Nhận diện: 'đã xuất hiện chưa' trong nhiều nhóm (hàng, cột, ô 3×3). |
| Tùy chọn | [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | [✓](../DSA/Medium/0128_longest_consecutive_sequence.ipynb) | Dùng set và chỉ bắt đầu đếm từ đầu dãy (x−1 không có trong set), nên tổng là O(n) khấu hao. Luyện lập luận độ phức tạp. |
| Nâng cao (ghép) | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) *(bài Ghép của S04, ngày 2)* | Hard | [✓](../DSA/Hard/0076_minimum_window_substring.ipynb) | Cửa sổ ngắn nhất + Counter + biến 'đủ bao nhiêu loại ký tự'. |
| Nâng cao (ghép) | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) *(bài Ghép của S19, ngày 7)* | Hard | [✓](../DSA/Hard/0127_word_ladder.ipynb) | BFS trên không gian trạng thái (mỗi từ là một đỉnh). |

### S02 · Prefix sum (và mảng hiệu)

*Ngày 1 · Tiên quyết của schema: S01*

**Bài neo: [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)** — Medium · notebook [✓](../DSA/Medium/0560_subarray_sum_equals_k.ipynb)

- **Dạng và kiến thức đại diện:** Prefix sum + bảng băm đếm số tiền tố
- **Lý do chọn:** Hợp nhất hai ý: hiệu hai tiền tố, và đếm phần bù như Two Sum. Đây là khuôn mẫu cho cả họ 'đếm đoạn con có tính chất X'. Mảng có số âm nên cửa sổ trượt sai, vì vậy bài này là một nửa của cặp đối chứng quan trọng nhất (209 ↔ 560).
- **Kiến thức tiên quyết:** S01 (bài 1), 303
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [303. Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Easy | [✓](../DSA/Easy/0303_range_sum_query_immutable.ipynb) | Công thức P[r+1] − P[l] ở dạng thuần. |
| Củng cố (đồng cấu) | [525. Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | [✓](../DSA/Medium/0525_contiguous_array.ipynb) | Đổi 0 → −1 rồi tìm hai tiền tố bằng nhau ở xa nhau nhất (lưu chỉ số xuất hiện đầu tiên). Đồng cấu với 560, nhưng hỏi 'dài nhất' thay vì 'đếm'. |
| Đối chứng (ranh giới) | [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) *(dùng chung, xem S04)* | Medium | [✓](../DSA/Medium/0209_minimum_size_subarray_sum.ipynb) | Mọi số dương nên cửa sổ trượt đúng và O(1) bộ nhớ. |
| Nhận diện (plan-only) | [974. Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | [✓](../DSA/Medium/0974_subarray_sums_divisible_by_k.ipynb) | Nhận diện: 'chia hết cho k' → tiền tố mod k + đếm. |
| Tùy chọn | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | [✓](../DSA/Medium/0238_product_of_array_except_self.ipynb) | Tích tiền tố × tích hậu tố, không dùng phép chia. Mở rộng từ 'tiền tố' sang 'tiền tố + hậu tố'. |
| Nâng cao (ghép) | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) *(bài Ghép của S03, ngày 3)* | Hard | [✓](../DSA/Hard/0042_trapping_rain_water.ipynb) | Hai con trỏ + giá trị lớn nhất hai phía (còn có cách prefix max và ngăn xếp đơn điệu). |
| Nâng cao (kiểm tra, chưa mở) | [862. Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | [✓](../DSA/Hard/0862_shortest_subarray_with_sum_at_least_k.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Prefix sum + deque đơn điệu. |
| Nâng cao (kiểm tra, chưa mở) | [2302. Count Subarrays With Score Less Than K](https://leetcode.com/problems/count-subarrays-with-score-less-than-k/) | Hard · 1808 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S03 · Hai con trỏ

*Ngày 1 · Tiên quyết của schema: N2*

**Bài neo: [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)** — Medium · notebook [✓](../DSA/Medium/0167_two_sum_ii_input_array_is_sorted.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Hai con trỏ ngược chiều trên mảng đã sắp xếp
- **Lý do chọn:** Thể hiện rõ nhất **bất biến loại trừ**: tổng quá nhỏ thì bỏ phần tử trái, vì nó không thể ghép với phần tử nào còn lại. Cùng bài toán với Two Sum nhưng điều kiện khác, tạo thành cặp đối chứng 1 ↔ 167.
- **Kiến thức tiên quyết:** N1; bài 1
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | [✓](../DSA/Easy/0283_move_zeroes.ipynb) | Hai con trỏ cùng chiều, đọc–ghi tại chỗ. |
| Củng cố (đồng cấu) | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | [✓](../DSA/Medium/0011_container_with_most_water.ipynb) | Cùng lập luận loại trừ (bỏ cạnh thấp hơn), bề ngoài là bài hình học. |
| Biến thể (mở rộng) | [15. 3Sum](https://leetcode.com/problems/3sum/) | Medium | [✓](../DSA/Medium/0015_3sum.ipynb) | Sắp xếp + cố định một phần tử + hai con trỏ + khử trùng lặp. Mở rộng sang k-Sum. |
| Đối chứng (ranh giới) | [1. Two Sum](https://leetcode.com/problems/two-sum/) *(dùng chung, xem S01)* | Easy | [✓](../DSA/Easy/0001_two_sum.ipynb) | Mảng chưa sắp xếp và cần chỉ số gốc thì dùng bảng băm. |
| Nâng cao (ghép) | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0042_trapping_rain_water.ipynb) | Hai con trỏ + giá trị lớn nhất hai phía (còn có cách prefix max và ngăn xếp đơn điệu). |
| Nhận diện (plan-only) | [881. Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Medium | [✓](../DSA/Medium/0881_boats_to_save_people.ipynb) | Nhận diện: sắp xếp + ghép người nặng nhất với người nhẹ nhất. |

### S04 · Cửa sổ trượt

*Ngày 1 · Tiên quyết của schema: S01, S03*

**Bài neo: [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)** — Medium · notebook [✓](../DSA/Medium/0003_longest_substring_without_repeating_characters.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Cửa sổ co giãn tìm đoạn dài nhất; trạng thái bằng set/dict
- **Lý do chọn:** Bài kinh điển nhất của dạng, notebook trong repo dùng chính bài này để giới thiệu Sliding Window. Có đủ 4 bước của khung: Mở rộng → Kiểm tra vi phạm → Co lại → Ghi nhận.
- **Kiến thức tiên quyết:** S01, S03
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium · 1655 | [✓](../DSA/Medium/1004_max_consecutive_ones_iii.ipynb) | 'Dài nhất với tối đa k số 0': cùng khung, trạng thái chỉ là một biến đếm. Kiểm tra khả năng nhận ra khung khi bề ngoài khác. |
| Biến thể (mở rộng) | [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | [✓](../DSA/Medium/0209_minimum_size_subarray_sum.ipynb) | Đảo mục tiêu thành **ngắn nhất**: co lại khi cửa sổ *còn hợp lệ*. |
| Đối chứng (ranh giới) | [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) *(dùng chung, xem S02)* | Medium | [✓](../DSA/Medium/0560_subarray_sum_equals_k.ipynb) | Có số âm nên điều kiện không đơn điệu và cửa sổ trượt sai. |
| Nâng cao (ghép) | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0076_minimum_window_substring.ipynb) | Cửa sổ ngắn nhất + Counter + biến 'đủ bao nhiêu loại ký tự'. |
| Nhận diện (plan-only) | [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | [✓](../DSA/Medium/0438_find_all_anagrams_in_a_string.ipynb) | Nhận diện: cửa sổ **cố định** + so khớp Counter. |
| Tùy chọn | [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | [✓](../DSA/Medium/0424_longest_repeating_character_replacement.ipynb) | Trạng thái phức tạp hơn (maxFreq), bất biến tinh tế. |
| Nâng cao (kiểm tra, chưa mở) | [2302. Count Subarrays With Score Less Than K](https://leetcode.com/problems/count-subarrays-with-score-less-than-k/) | Hard · 1808 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S05 · Sắp xếp làm tiền xử lý và bài toán khoảng

*Ngày 2 · Tiên quyết của schema: N2*

**Bài neo: [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/)** — Medium · notebook [✓](../DSA/Medium/0056_merge_intervals.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Sắp xếp theo đầu khoảng + một lượt duyệt gộp
- **Lý do chọn:** Bài khoảng kinh điển nhất. Dạy thói quen 'sắp xếp trước, rồi duyệt một lượt', là nền cho mọi bài lịch họp và khoảng.
- **Kiến thức tiên quyết:** sorted(key=…), N1
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [57. Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | [✓](../DSA/Medium/0057_insert_interval.ipynb) | Cùng logic gộp nhưng đầu vào đã sắp xếp, nên tách thành ba pha (trước / chồng / sau). |
| Đối chứng (ranh giới) | [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) *(dùng chung, xem S23)* | Medium | [✓](../DSA/Medium/0435_non_overlapping_intervals.ipynb) | Sắp theo **điểm cuối** để chọn được nhiều khoảng nhất (tham lam). |
| Nhận diện (plan-only) | [1094. Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium · 1441 | [✓](../DSA/Medium/1094_car_pooling.ipynb) | Nhận diện: 'có lúc nào vượt sức chứa' → sự kiện +1/−1 (quét) hoặc mảng hiệu. |
| Nhận diện (plan-only) | [1288. Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Medium · 1375 | [✓](../DSA/Medium/1288_remove_covered_intervals.ipynb) | Nhận diện: khoảng bị bao bởi khoảng khác → sắp theo (đầu tăng, cuối giảm). |
| Nâng cao (ghép) | [630. Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) *(bài Ghép của S12, ngày 7)* | Hard | [✓](../DSA/Hard/0630_course_schedule_iii.ipynb) | S05 + S23 + S12: sắp theo hạn chót + heap để bỏ khóa học dài nhất. |
| Nâng cao (kiểm tra, chưa mở) | [354. Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/) | Hard | [✓](../DSA/Hard/0354_russian_doll_envelopes.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Sắp xếp hai chiều + LIS. |
| Nâng cao (kiểm tra, chưa mở) | [1235. Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard · 2022 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S23 · Tham lam

*Ngày 2 · Tiên quyết của schema: S05*

**Bài neo: [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)** — Medium · notebook [✓](../DSA/Medium/0435_non_overlapping_intervals.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Tham lam sau sắp xếp + lập luận trao đổi
- **Lý do chọn:** Dạy cách *biện minh* cho tham lam: chọn khoảng kết thúc sớm nhất không bao giờ tệ hơn. Đây là cặp kỹ thuật phổ biến nhất trong Hard mở đầu (Greedy + Sorting). Cùng chủ đề khoảng với S05 nên học liền mạch.
- **Kiến thức tiên quyết:** S05
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [452. Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | [✓](../DSA/Medium/0452_minimum_number_of_arrows_to_burst_balloons.ipynb) | Đồng cấu trực tiếp (sắp theo đầu mút phải), bề ngoài là bắn bóng bay. |
| Đối chứng (ranh giới) | [322. Coin Change](https://leetcode.com/problems/coin-change/) *(dùng chung, xem S25)* | Medium | [✓](../DSA/Medium/0322_coin_change.ipynb) | Tham lam đổi tiền sai với mệnh giá {1, 3, 4}, số tiền 6 → cần QHĐ (ngày 6). |
| Nhận diện (plan-only) | [763. Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | [✓](../DSA/Medium/0763_partition_labels.ipynb) | Nhận diện: lần xuất hiện cuối cùng của mỗi chữ + mở rộng biên. |
| Tùy chọn | [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | [✓](../DSA/Medium/0045_jump_game_ii.ipynb) | Tham lam theo 'tầng phủ' (giống BFS theo tầng). Là kiểu tham lam không cần sắp xếp. |
| Tùy chọn | [134. Gas Station](https://leetcode.com/problems/gas-station/) | Medium | [✓](../DSA/Medium/0134_gas_station.ipynb) | Lập luận 'nếu thiếu xăng thì đặt lại điểm xuất phát'. |
| Nâng cao (ghép) | [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) *(bài Ghép của S07, ngày 7)* | Hard | [✓](../DSA/Hard/0410_split_array_largest_sum.ipynb) | TKNP trên đáp án + kiểm tra tham lam; cũng giải được bằng QHĐ. |
| Nâng cao (ghép) | [630. Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) *(bài Ghép của S12, ngày 7)* | Hard | [✓](../DSA/Hard/0630_course_schedule_iii.ipynb) | S05 + S23 + S12: sắp theo hạn chót + heap để bỏ khóa học dài nhất. |

### S06 · Tìm kiếm nhị phân trên mảng

*Ngày 2 · Tiên quyết của schema: S05*

**Bài neo: [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)** — Medium · notebook [✓](../DSA/Medium/0034_find_first_and_last_position_of_element_in_sorted_array.ipynb)

- **Dạng và kiến thức đại diện:** Tìm kiếm nhị phân biên trái / biên phải (lower/upper bound)
- **Lý do chọn:** Buộc người học thuộc **một** khung nửa mở xử lý được cả hai biên, đúng chỗ dễ lệch một đơn vị nhất. Bài 704 quá đơn giản để làm bài neo.
- **Kiến thức tiên quyết:** 704; mảng đã sắp xếp
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [704. Binary Search](https://leetcode.com/problems/binary-search/) | Easy | [✓](../DSA/Easy/0704_binary_search.ipynb) | Khung cơ bản. |
| Củng cố (đồng cấu) | [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | [✓](../DSA/Medium/0153_find_minimum_in_rotated_sorted_array.ipynb) | Tìm chỉ số đầu tiên thỏa nums[i] ≤ nums[−1]: cùng khung lower_bound trên một vị từ đơn điệu, không có target. |
| Đối chứng (ranh giới) | [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) *(dùng chung, xem S07)* | Medium | [✓](../DSA/Medium/0875_koko_eating_bananas.ipynb) | Không có mảng để tìm vị trí; tìm kiếm trên *giá trị đáp án*. |
| Nhận diện (plan-only) | [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | [✓](../DSA/Medium/0074_search_a_2d_matrix.ipynb) | Nhận diện: ma trận 2D thực chất là một mảng đã sắp xếp. |
| Tùy chọn | [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | [✓](../DSA/Medium/0033_search_in_rotated_sorted_array.ipynb) | Thêm một tầng suy luận: nửa nào đang được sắp xếp. |
| Nâng cao (kiểm tra, chưa mở) | [1235. Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard · 2022 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S07 · Tìm kiếm nhị phân trên đáp án

*Ngày 2 · Tiên quyết của schema: S06, S23*

**Bài neo: [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)** — Medium · notebook [✓](../DSA/Medium/0875_koko_eating_bananas.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Tìm kiếm nhị phân trên không gian đáp án với hàm ok(k) đơn điệu
- **Lý do chọn:** Hàm kiểm tra dễ hiểu (tổng ⌈p/k⌉ ≤ h), tính đơn điệu hiển nhiên. Là khuôn mẫu cho họ bài 'giá trị nhỏ nhất sao cho làm kịp'.
- **Kiến thức tiên quyết:** S06; hàm kiểm tra tham lam (S23)
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium · 1725 | [✓](../DSA/Medium/1011_capacity_to_ship_packages_within_d_days.ipynb) | Cùng khung; ok(cap) là tham lam xếp hàng theo thứ tự. |
| Đối chứng (ranh giới) | [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) *(dùng chung, xem S06)* | Medium | [✓](../DSA/Medium/0034_find_first_and_last_position_of_element_in_sorted_array.ipynb) | Có mảng sắp xếp sẵn để tìm vị trí. |
| Nâng cao (ghép) | [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0410_split_array_largest_sum.ipynb) | TKNP trên đáp án + kiểm tra tham lam; cũng giải được bằng QHĐ. |
| Nhận diện (plan-only) | [1552. Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls/) | Medium · 1919 | [✓](../DSA/Medium/1552_magnetic_force_between_two_balls.ipynb) | Nhận diện: 'lớn nhất của khoảng cách nhỏ nhất' → TKNP trên đáp án theo chiều ngược lại. |
| Tùy chọn | [1482. Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Medium · 1945 | [✓](../DSA/Medium/1482_minimum_number_of_days_to_make_m_bouquets.ipynb) | Nhận diện: 'ngày nhỏ nhất để đủ m bó hoa'. |
| Nâng cao (kiểm tra, chưa mở) | [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | [✓](../DSA/Hard/0778_swim_in_rising_water.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Ba cách: Dijkstra minimax, TKNP + BFS, DSU. |

### S08 · Ngăn xếp

*Ngày 2 · Tiên quyết của schema: N2*

**Bài neo: [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)** — Easy · notebook [✓](../DSA/Easy/0020_valid_parentheses.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Ngăn xếp: ghép với phần tử gần nhất chưa được ghép
- **Lý do chọn:** Hình mẫu LIFO thuần nhất, là khuôn cho mọi bài 'lồng nhau'.
- **Kiến thức tiên quyết:** N2 (dùng list làm ngăn xếp)
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [735. Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium | [✓](../DSA/Medium/0735_asteroid_collision.ipynb) | Cùng ý 'phần tử gần nhất chưa được giải quyết', nhưng là bài mô phỏng va chạm. |
| Đối chứng (ranh giới) | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) *(dùng chung, xem S09)* | Medium | [✓](../DSA/Medium/0739_daily_temperatures.ipynb) | Cần phần tử lớn hơn *kế tiếp* thì phải giữ ngăn xếp đơn điệu. |
| Nhận diện (plan-only) | [71. Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | [✓](../DSA/Medium/0071_simplify_path.ipynb) | Nhận diện: '..' là pop, tên thư mục là push. |
| Tùy chọn | [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | [✓](../DSA/Medium/0150_evaluate_reverse_polish_notation.ipynb) | Ngăn xếp giữ toán hạng đang chờ, là nền cho các bài máy tính biểu thức. |
| Tùy chọn | [155. Min Stack](https://leetcode.com/problems/min-stack/) | Medium | [✓](../DSA/Medium/0155_min_stack.ipynb) | Thiết kế: ngăn xếp phụ giữ giá trị nhỏ nhất. |
| Nâng cao (kiểm tra, chưa mở) | [32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard | [✓](../DSA/Hard/0032_longest_valid_parentheses.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Ngăn xếp chỉ số hoặc QHĐ. |

### S09 · Ngăn xếp đơn điệu

*Ngày 3 · Tiên quyết của schema: S08*

**Bài neo: [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)** — Medium · notebook [✓](../DSA/Medium/0739_daily_temperatures.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Ngăn xếp đơn điệu: phần tử lớn hơn kế tiếp
- **Lý do chọn:** Thể hiện trực quan nhất ý 'pop là lúc tìm ra đáp án cho phần tử bị pop'. Mỗi phần tử vào và ra một lần nên tổng O(n) khấu hao.
- **Kiến thức tiên quyết:** S08; N1 (phân tích khấu hao)
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium | [✓](../DSA/Medium/0901_online_stock_span.ipynb) | 'Phần tử trước đó lớn hơn' trên luồng dữ liệu (bài thiết kế): cùng khung, bề ngoài khác. |
| Biến thể (mở rộng) | [907. Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Medium | [✓](../DSA/Medium/0907_sum_of_subarray_minimums.ipynb) | Dùng biên trái/phải của mỗi phần tử để tính **đóng góp**. Bước đệm trực tiếp cho 84. |
| Đối chứng (ranh giới) | [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) *(dùng chung, xem S12)* | Easy · 1172 | [✓](../DSA/Easy/1046_last_stone_weight.ipynb) | Cần phần tử lớn nhất *toàn cục* trong tập thay đổi thì dùng heap. |
| Nâng cao (ghép) | [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0084_largest_rectangle_in_histogram.ipynb) | Biên nhỏ hơn gần nhất ở hai phía → diện tích lớn nhất. |
| Nhận diện (plan-only) | [503. Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium | [✓](../DSA/Medium/0503_next_greater_element_ii.ipynb) | Nhận diện: phần tử lớn hơn kế tiếp trên mảng vòng (duyệt 2n). |
| Nâng cao (ghép) | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) *(bài Ghép của S03, ngày 3)* | Hard | [✓](../DSA/Hard/0042_trapping_rain_water.ipynb) | Hai con trỏ + giá trị lớn nhất hai phía (còn có cách prefix max và ngăn xếp đơn điệu). |

### S10 · Deque đơn điệu

*Ngày 3 · Tiên quyết của schema: S04, S09*

**Bài neo: [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)** — Hard · notebook [✓](../DSA/Hard/0239_sliding_window_maximum.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Deque đơn điệu = cửa sổ trượt (S04) + ngăn xếp đơn điệu (S09)
- **Lý do chọn:** Bài Hard đầu tiên được học như kiến thức mới, vì nó chỉ là ghép hai schema đã vững. 69% bài mang nhãn Monotonic Queue là Hard, nên đây là cửa vào Hard mở đầu. So sánh thêm với lời giải heap + xóa lười.
- **Kiến thức tiên quyết:** S04, S09 (S12 cho cách dùng heap)
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | Medium · 1672 | [✓](../DSA/Medium/1438_longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit.ipynb) | Hai deque (max và min) + cửa sổ co giãn: đồng cấu với bề ngoài khác. |
| Nhận diện (plan-only) | [1696. Jump Game VI](https://leetcode.com/problems/jump-game-vi/) | Medium · 1954 | [✓](../DSA/Medium/1696_jump_game_vi.ipynb) | Nhận diện (từ ngày 6): QHĐ lấy max của k trạng thái trước → deque. |
| Nâng cao (kiểm tra, chưa mở) | [862. Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | [✓](../DSA/Hard/0862_shortest_subarray_with_sum_at_least_k.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Prefix sum + deque đơn điệu. |

### S11 · Danh sách liên kết

*Ngày 3 · Tiên quyết của schema: S03*

**Bài neo: [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)** — Easy · notebook [✓](../DSA/Easy/0206_reverse_linked_list.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Thao tác con trỏ next; viết cả cách lặp và cách đệ quy
- **Lý do chọn:** Thao tác nền tảng nhất. Viết được cả hai cách là đã tập trước tư duy đệ quy, chuẩn bị cho ngày 4.
- **Kiến thức tiên quyết:** S03; lớp ListNode
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | [✓](../DSA/Easy/0021_merge_two_sorted_lists.ipynb) | Nút giả + hai con trỏ trộn: cùng kỹ năng nối lại con trỏ. |
| Nhận diện (plan-only) | [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | [✓](../DSA/Medium/0019_remove_nth_node_from_end_of_list.ipynb) | Nhận diện: hai con trỏ cách nhau n bước. |
| Tùy chọn | [143. Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | [✓](../DSA/Medium/0143_reorder_list.ipynb) | **Tổng hợp** ba kỹ năng con: tìm điểm giữa (nhanh–chậm), đảo nửa sau, trộn xen kẽ. |
| Tùy chọn | [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | [✓](../DSA/Medium/0146_lru_cache.ipynb) | S01 + S11: danh sách liên kết đôi + bảng băm, bài thiết kế kinh điển. |
| Tùy chọn | [142. Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | [✓](../DSA/Medium/0142_linked_list_cycle_ii.ipynb) | Nhanh–chậm + chứng minh vị trí bắt đầu chu trình. |
| Nâng cao (kiểm tra, chưa mở) | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | [✓](../DSA/Hard/0023_merge_k_sorted_lists.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Trộn k danh sách bằng heap. |
| Nâng cao (kiểm tra, chưa mở) | [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | [✓](../DSA/Hard/0025_reverse_nodes_in_k_group.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Đảo từng nhóm k nút. |

### S12 · Heap / hàng đợi ưu tiên

*Ngày 3 · Tiên quyết của schema: S05*

**Bài neo: [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)** — Medium · notebook [✓](../DSA/Medium/0215_kth_largest_element_in_an_array.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Heap kích thước k cho bài top-k
- **Lý do chọn:** So sánh trực tiếp ba cách: sắp xếp O(n log n), heap O(n log k), quickselect O(n) trung bình. Từ đó hiểu khi nào đáng dùng heap.
- **Kiến thức tiên quyết:** S05; heapq
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy · 1172 | [✓](../DSA/Easy/1046_last_stone_weight.ipynb) | Làm quen API heapq; dùng −x để có max-heap. |
| Củng cố (đồng cấu) | [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | [✓](../DSA/Medium/0973_k_closest_points_to_origin.ipynb) | Top-k với khóa khác (khoảng cách): đồng cấu. |
| Đối chứng (ranh giới) | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) *(dùng chung, xem S09)* | Medium | [✓](../DSA/Medium/0739_daily_temperatures.ipynb) | Cần phần tử gần nhất theo *vị trí* thì dùng ngăn xếp đơn điệu. |
| Nâng cao (ghép) | [630. Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0630_course_schedule_iii.ipynb) | S05 + S23 + S12: sắp theo hạn chót + heap để bỏ khóa học dài nhất. |
| Nhận diện (plan-only) | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | [✓](../DSA/Medium/0347_top_k_frequent_elements.ipynb) | Nhận diện: đếm + top-k (heap hoặc bucket sort O(n)). |
| Tùy chọn | [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | [✓](../DSA/Medium/0621_task_scheduler.ipynb) | Heap + tham lam mô phỏng theo chu kỳ. Bước đệm cho 630. |
| Nâng cao (kiểm tra, chưa mở) | [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | [✓](../DSA/Hard/0295_find_median_from_data_stream.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Hai heap giữ hai nửa dữ liệu để lấy trung vị. |
| Nâng cao (kiểm tra, chưa mở) | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | [✓](../DSA/Hard/0023_merge_k_sorted_lists.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Trộn k danh sách bằng heap. |

### S18 · Thao tác bit

*Ngày 3 · Tiên quyết của schema: N2*

**Bài neo: [136. Single Number](https://leetcode.com/problems/single-number/)** — Easy · notebook [✓](../DSA/Easy/0136_single_number.ipynb) · NC150

- **Dạng và kiến thức đại diện:** XOR triệt tiêu: x ^ x = 0
- **Lý do chọn:** Tính chất XOR dùng nhiều nhất, giải trong một dòng nhưng cần hiểu vì sao đúng.
- **Kiến thức tiên quyết:** Biểu diễn nhị phân
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [268. Missing Number](https://leetcode.com/problems/missing-number/) | Easy | [✓](../DSA/Easy/0268_missing_number.ipynb) | XOR giữa chỉ số và giá trị. |
| Nhận diện (plan-only) | [338. Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | [✓](../DSA/Easy/0338_counting_bits.ipynb) | Nhận diện: bits[i] = bits[i >> 1] + (i & 1), thao tác bit kết hợp QHĐ sơ khai. |
| Nhận diện (plan-only) | [191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | [✓](../DSA/Easy/0191_number_of_1_bits.ipynb) | Nhận diện: n & (n − 1) xóa bit 1 thấp nhất. |

### N3 · Đệ quy căn bản

*Ngày 4 · Tiên quyết của schema: N2*

**Bài neo: [509. Fibonacci Number](https://leetcode.com/problems/fibonacci-number/)** — Easy · notebook [✓](../DSA/Easy/0509_fibonacci_number.ipynb)

- **Dạng và kiến thức đại diện:** Đệ quy: trường hợp cơ sở, cây đệ quy, ngăn xếp lời gọi, độ phức tạp mũ
- **Lý do chọn:** Vẽ được cây đệ quy và thấy các lời gọi lặp lại. Bài này sẽ được giải lại ở ngày 6 bằng @cache, làm cầu nối từ đệ quy sang QHĐ.
- **Kiến thức tiên quyết:** Hàm, lời gọi hàm
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

### S13 · DFS trên cây: từ dưới lên / từ trên xuống

*Ngày 4 · Tiên quyết của schema: N3*

**Bài neo: [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)** — Easy · notebook [✓](../DSA/Easy/0543_diameter_of_binary_tree.ipynb) · NC150

- **Dạng và kiến thức đại diện:** DFS từ dưới lên: trả về chiều cao, đồng thời cập nhật đáp án toàn cục
- **Lý do chọn:** Khuôn 'trả về một thứ, cập nhật một thứ khác' chính là khuôn của Hard 124. Bài Easy nhưng chứa ý quan trọng nhất của DFS trên cây.
- **Kiến thức tiên quyết:** N3; bài 104
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | [✓](../DSA/Easy/0104_maximum_depth_of_binary_tree.ipynb) | Đệ quy cây đơn giản nhất. |
| Củng cố (đồng cấu) | [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | [✓](../DSA/Easy/0110_balanced_binary_tree.ipynb) | Từ dưới lên, dùng giá trị đặc biệt −1 để báo 'không cân bằng'. |
| Đối chứng (ranh giới) | [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium · 1360 | [✓](../DSA/Medium/1448_count_good_nodes_in_binary_tree.ipynb) | Hướng ngược với 543: truyền giá trị lớn nhất *xuống* theo đường đi (từ trên xuống). Cặp 543 ↔ 1448 tạo câu hỏi phân biệt 'thông tin đi xuống hay đi lên?'. |
| Đối chứng (ranh giới) | [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) *(dùng chung, xem S15)* | Medium | [✓](../DSA/Medium/0098_validate_binary_search_tree.ipynb) | Khoảng hợp lệ được truyền *xuống*, chứ không trả lên. |
| Nâng cao (ghép) | [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0124_binary_tree_maximum_path_sum.ipynb) | Từ dưới lên: trả về nhánh tốt nhất, cập nhật đường đi qua nút. |
| Nhận diện (plan-only) | [437. Path Sum III](https://leetcode.com/problems/path-sum-iii/) | Medium | [✓](../DSA/Medium/0437_path_sum_iii.ipynb) | Nhận diện: DFS + prefix sum trên đường đi (ghép S13 + S02). |
| Tùy chọn | [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | [✓](../DSA/Medium/0236_lowest_common_ancestor_of_a_binary_tree.ipynb) | Hàm trả về **nút** thay vì số; lập luận theo từng trường hợp. |
| Tùy chọn | [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | [✓](../DSA/Medium/0105_construct_binary_tree_from_preorder_and_inorder_traversal.ipynb) | Chia để trị + bảng băm vị trí trong mảng duyệt giữa. |

### S14 · BFS theo tầng

*Ngày 4 · Tiên quyết của schema: S13*

**Bài neo: [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)** — Medium · notebook [✓](../DSA/Medium/0102_binary_tree_level_order_traversal.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** BFS theo tầng với deque và vòng for _ in range(len(q))
- **Lý do chọn:** Khung BFS chuẩn. Đây là bước đệm trực tiếp cho BFS trên đồ thị (S19).
- **Kiến thức tiên quyết:** S13; deque
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | [✓](../DSA/Medium/0199_binary_tree_right_side_view.ipynb) | Lấy phần tử cuối của mỗi tầng: cùng khung BFS theo tầng, câu hỏi khác. |
| Nhận diện (plan-only) | [111. Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy | [✓](../DSA/Easy/0111_minimum_depth_of_binary_tree.ipynb) | Nhận diện: BFS dừng ở lá đầu tiên gặp được = đường ngắn nhất. |

### S15 · Cây nhị phân tìm kiếm (BST)

*Ngày 4 · Tiên quyết của schema: S13, S06*

**Bài neo: [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)** — Medium · notebook [✓](../DSA/Medium/0098_validate_binary_search_tree.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Tính chất BST toàn cục: truyền khoảng (lo, hi) xuống, hoặc kiểm tra duyệt giữa tăng dần
- **Lý do chọn:** Có một bẫy kinh điển: chỉ so nút với con trực tiếp là sai. Bài dạy rằng tính chất BST là tính chất toàn cục.
- **Kiến thức tiên quyết:** S13
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | [✓](../DSA/Medium/0230_kth_smallest_element_in_a_bst.ipynb) | Duyệt giữa cho dãy tăng dần; dừng ở phần tử thứ k. |
| Nhận diện (plan-only) | [701. Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | Medium | [✓](../DSA/Medium/0701_insert_into_a_binary_search_tree.ipynb) | Nhận diện: chèn theo hướng so sánh. |
| Tùy chọn | [235. Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | [✓](../DSA/Medium/0235_lowest_common_ancestor_of_a_binary_search_tree.ipynb) | Tận dụng thứ tự của BST để đi một đường O(h). Đối chứng với 236 (cây nhị phân thường). |

### S17 · Quay lui

*Ngày 4 · Tiên quyết của schema: N3, S13*

**Bài neo: [78. Subsets](https://leetcode.com/problems/subsets/)** — Medium · notebook [✓](../DSA/Medium/0078_subsets.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Quay lui: khung chọn → đệ quy → hoàn tác trên cây quyết định chọn/không chọn
- **Lý do chọn:** Cây quyết định đơn giản nhất. Bài này còn giải được bằng bitmask, nối với S18.
- **Kiến thức tiên quyết:** N3, S13
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [39. Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | [✓](../DSA/Medium/0039_combination_sum.ipynb) | Tập con cho phép dùng lại phần tử + cắt tỉa theo tổng. |
| Biến thể (mở rộng) | [46. Permutations](https://leetcode.com/problems/permutations/) | Medium | [✓](../DSA/Medium/0046_permutations.ipynb) | Cấu trúc khác: mảng `used`, mỗi vị trí chọn từ các phần tử còn lại. |
| Biến thể (mở rộng) | [79. Word Search](https://leetcode.com/problems/word-search/) | Medium | [✓](../DSA/Medium/0079_word_search.ipynb) | Quay lui trên lưới: đánh dấu rồi khôi phục ô. Là nền cho 212. |
| Đối chứng (ranh giới) | [377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) *(dùng chung, xem S25)* | Medium | [✓](../DSA/Medium/0377_combination_sum_iv.ipynb) | Chỉ cần *đếm* số cách (thứ tự khác tính là khác) → QHĐ, không liệt kê. |
| Nhận diện (plan-only) | [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | [✓](../DSA/Medium/0131_palindrome_partitioning.ipynb) | Nhận diện: liệt kê mọi cách cắt chuỗi thành các palindrome. |
| Tùy chọn | [90. Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | [✓](../DSA/Medium/0090_subsets_ii.ipynb) | Đầu vào có phần tử trùng: sắp xếp + bỏ qua phần tử giống phần tử trước. |
| Nâng cao (ghép) | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) *(bài Ghép của S16, ngày 7)* | Hard | [✓](../DSA/Hard/0212_word_search_ii.ipynb) | S16 + S17: trie cắt tỉa cho quay lui trên lưới. |
| Nâng cao (kiểm tra, chưa mở) | [51. N-Queens](https://leetcode.com/problems/n-queens/) | Hard | [✓](../DSA/Hard/0051_n_queens.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Quay lui + cắt tỉa (cột, hai đường chéo). |

### S16 · Trie

*Ngày 5 · Tiên quyết của schema: S01, S13*

**Bài neo: [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)** — Medium · notebook [✓](../DSA/Medium/0208_implement_trie_prefix_tree.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Cây tiền tố bằng dict lồng nhau: insert / search / startsWith
- **Lý do chọn:** Cài đặt chuẩn, ngắn gọn; là nền cho các bài về tiền tố.
- **Kiến thức tiên quyết:** S01, S13
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [1268. Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium · 1573 | [✓](../DSA/Medium/1268_search_suggestions_system.ipynb) | Gợi ý theo tiền tố: cùng trie nhưng bề ngoài là hệ thống gợi ý tìm kiếm. Cũng giải được bằng sắp xếp + bisect. |
| Biến thể (mở rộng) | [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | [✓](../DSA/Medium/0211_design_add_and_search_words_data_structure.ipynb) | Ký tự đại diện '.' → DFS trên trie. |
| Đối chứng (ranh giới) | [139. Word Break](https://leetcode.com/problems/word-break/) *(dùng chung, xem S24)* | Medium | [✓](../DSA/Medium/0139_word_break.ipynb) | Chỉ cần tra từ đầy đủ thì một set là đủ, không cần trie. |
| Nâng cao (ghép) | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0212_word_search_ii.ipynb) | S16 + S17: trie cắt tỉa cho quay lui trên lưới. |

### S19 · Duyệt đồ thị và lưới

*Ngày 5 · Tiên quyết của schema: S13, S14*

**Bài neo: [200. Number of Islands](https://leetcode.com/problems/number-of-islands/)** — Medium · notebook [✓](../DSA/Medium/0200_number_of_islands.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** DFS/BFS trên lưới, đếm thành phần liên thông
- **Lý do chọn:** Bài đồ thị kinh điển nhất; lưới chính là một đồ thị ẩn. Giải được bằng DFS, BFS và DSU nên tiện so sánh ba cách.
- **Kiến thức tiên quyết:** S13, S14
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | [✓](../DSA/Medium/0547_number_of_provinces.ipynb) | Đếm thành phần trên ma trận kề: bề ngoài khác hẳn lưới. |
| Biến thể (mở rộng) | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | [✓](../DSA/Medium/0994_rotting_oranges.ipynb) | BFS **đa nguồn**; số phút = số tầng. |
| Đối chứng (ranh giới) | [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) *(dùng chung, xem S22)* | Medium | [✓](../DSA/Medium/0743_network_delay_time.ipynb) | Cạnh có trọng số khác nhau thì BFS sai → dùng Dijkstra. |
| Nâng cao (ghép) | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0127_word_ladder.ipynb) | BFS trên không gian trạng thái (mỗi từ là một đỉnh). |
| Nhận diện (plan-only) | [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | [✓](../DSA/Medium/0695_max_area_of_island.ipynb) | Nhận diện: diện tích thành phần liên thông lớn nhất. |
| Tùy chọn | [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | [✓](../DSA/Medium/0417_pacific_atlantic_water_flow.ipynb) | Đảo chiều: tìm kiếm ngược từ biên vào trong. |
| Nâng cao (ghép) | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) *(bài Ghép của S20, ngày 7)* | Hard | [✓](../DSA/Hard/0329_longest_increasing_path_in_a_matrix.ipynb) | QHĐ trên DAG ẩn trong lưới (DFS có nhớ hoặc tô-pô). |
| Nâng cao (kiểm tra, chưa mở) | [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | [✓](../DSA/Hard/0778_swim_in_rising_water.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Ba cách: Dijkstra minimax, TKNP + BFS, DSU. |

### S20 · Sắp xếp tô-pô và phát hiện chu trình

*Ngày 5 · Tiên quyết của schema: S19*

**Bài neo: [207. Course Schedule](https://leetcode.com/problems/course-schedule/)** — Medium · notebook [✓](../DSA/Medium/0207_course_schedule.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Thuật toán Kahn / DFS ba màu để phát hiện chu trình có hướng
- **Lý do chọn:** Bài tô-pô kinh điển nhất, giải được cả hai cách.
- **Kiến thức tiên quyết:** S19
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [2115. Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | Medium · 1678 | [✓](../DSA/Medium/2115_find_all_possible_recipes_from_given_supplies.ipynb) | Tô-pô trên đồ thị nguyên liệu → món ăn: bề ngoài khác. |
| Nâng cao (ghép) | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) *(xem mục Ghép)* | Hard | [✓](../DSA/Hard/0329_longest_increasing_path_in_a_matrix.ipynb) | QHĐ trên DAG ẩn trong lưới (DFS có nhớ hoặc tô-pô). |
| Nhận diện (plan-only) | [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | [✓](../DSA/Medium/0210_course_schedule_ii.ipynb) | Nhận diện: trả về thứ tự học hợp lệ. |
| Tùy chọn | [802. Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Medium | [✓](../DSA/Medium/0802_find_eventual_safe_states.ipynb) | Đảo chiều cạnh + Kahn, hoặc DFS ba màu. |
| Nâng cao (kiểm tra, chưa mở) | [2050. Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | Hard · 2084 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S21 · Union-Find (DSU)

*Ngày 5 · Tiên quyết của schema: S19*

**Bài neo: [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/)** — Medium · notebook [✓](../DSA/Medium/0684_redundant_connection.ipynb) · NC150

- **Dạng và kiến thức đại diện:** DSU có nén đường đi + hợp theo kích thước; cạnh tạo chu trình
- **Lý do chọn:** Khung DSU thuần, kết quả dễ kiểm tra.
- **Kiến thức tiên quyết:** S19
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [990. Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | Medium | [✓](../DSA/Medium/0990_satisfiability_of_equality_equations.ipynb) | Gộp các phương trình '==' trước, kiểm tra '!=' sau. |
| Đối chứng (ranh giới) | [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) *(dùng chung, xem S19)* | Medium | [✓](../DSA/Medium/0547_number_of_provinces.ipynb) | Giải lại bài 547 bằng DSU và so với DFS. |
| Nhận diện (plan-only) | [1319. Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | Medium · 1633 | [✓](../DSA/Medium/1319_number_of_operations_to_make_network_connected.ipynb) | Nhận diện: số thành phần − 1 = số dây cần nối thêm. |
| Tùy chọn | [721. Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | [✓](../DSA/Medium/0721_accounts_merge.ipynb) | DSU trên chuỗi (email) + gom nhóm bằng bảng băm. |
| Tùy chọn | [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium · 1857 | [✓](../DSA/Medium/1584_min_cost_to_connect_all_points.ipynb) | Kruskal = sắp xếp cạnh (S05) + DSU (S21). |
| Nâng cao (kiểm tra, chưa mở) | [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | [✓](../DSA/Hard/0778_swim_in_rising_water.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Ba cách: Dijkstra minimax, TKNP + BFS, DSU. |
| Nâng cao (kiểm tra, chưa mở) | [1579. Remove Max Number of Edges to Keep Graph Fully Traversable](https://leetcode.com/problems/remove-max-number-of-edges-to-keep-graph-fully-traversable/) | Hard · 2131 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S22 · Dijkstra

*Ngày 5 · Tiên quyết của schema: S19, S12*

**Bài neo: [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/)** — Medium · notebook [✓](../DSA/Medium/0743_network_delay_time.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Dijkstra chuẩn với heapq; bỏ qua mục đã cũ trong heap
- **Lý do chọn:** Cài đặt chuẩn trên đồ thị có hướng, có trọng số.
- **Kiến thức tiên quyết:** S19, S12
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [1631. Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium · 1947 | [✓](../DSA/Medium/1631_path_with_minimum_effort.ipynb) | Chi phí đường đi = cạnh lớn nhất (minimax) trên lưới. |
| Đối chứng (ranh giới) | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) *(dùng chung, xem S19)* | Medium | [✓](../DSA/Medium/0994_rotting_oranges.ipynb) | Mọi cạnh cùng trọng số thì BFS là đủ. |
| Nhận diện (plan-only) | [1514. Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) | Medium · 1846 | [✓](../DSA/Medium/1514_path_with_maximum_probability.ipynb) | Nhận diện: nhân xác suất, tìm đường lớn nhất. |
| Tùy chọn | [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | [✓](../DSA/Medium/0787_cheapest_flights_within_k_stops.ipynb) | Giới hạn số chặng làm Dijkstra thuần sai → Bellman-Ford / BFS theo tầng. Dạy **ranh giới** của Dijkstra. |
| Nâng cao (kiểm tra, chưa mở) | [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | [✓](../DSA/Hard/0778_swim_in_rising_water.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Ba cách: Dijkstra minimax, TKNP + BFS, DSU. |

### S24 · QHĐ 1 chiều (từ đệ quy có nhớ sang bảng)

*Ngày 6 · Tiên quyết của schema: S17, N3*

**Bài neo: [198. House Robber](https://leetcode.com/problems/house-robber/)** — Medium · notebook [✓](../DSA/Medium/0198_house_robber.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** QHĐ 1 chiều chọn/bỏ; đi qua 4 phiên bản: đệ quy → @cache → bảng → bộ nhớ O(1)
- **Lý do chọn:** Trạng thái rõ ràng, truy hồi chỉ có hai nhánh. Đây là bài đẹp nhất để dạy *quy trình* 5 bước của QHĐ.
- **Kiến thức tiên quyết:** S17, N3, bài 509 / 70
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | [✓](../DSA/Easy/0070_climbing_stairs.ipynb) | Giải lại cùng bài 509, lần này có @cache. |
| Củng cố (đồng cấu) | [740. Delete and Earn](https://leetcode.com/problems/delete-and-earn/) | Medium | [✓](../DSA/Medium/0740_delete_and_earn.ipynb) | Gom điểm theo giá trị thì bài trở thành đúng House Robber: một đồng cấu 'ẩn'. |
| Biến thể (mở rộng) | [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | [✓](../DSA/Medium/0053_maximum_subarray.ipynb) | Trạng thái 'tốt nhất **kết thúc tại** i' (Kadane): kiểu định nghĩa trạng thái thứ hai. |
| Biến thể (mở rộng) | [139. Word Break](https://leetcode.com/problems/word-break/) | Medium | [✓](../DSA/Medium/0139_word_break.ipynb) | dp trên tiền tố, có vòng lặp bên trong; nối với set/trie. |
| Nhận diện (plan-only) | [91. Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | [✓](../DSA/Medium/0091_decode_ways.ipynb) | Nhận diện: đếm số cách giải mã (giống leo cầu thang có điều kiện). |
| Tùy chọn | [213. House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | [✓](../DSA/Medium/0213_house_robber_ii.ipynb) | Mảng vòng → chạy House Robber hai lần. |
| Tùy chọn | [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | [✓](../DSA/Medium/0152_maximum_product_subarray.ipynb) | Phải giữ cả giá trị lớn nhất và nhỏ nhất vì có số âm. |
| Nâng cao (ghép) | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) *(bài Ghép của S20, ngày 7)* | Hard | [✓](../DSA/Hard/0329_longest_increasing_path_in_a_matrix.ipynb) | QHĐ trên DAG ẩn trong lưới (DFS có nhớ hoặc tô-pô). |
| Nâng cao (ghép) | [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) *(bài Ghép của S07, ngày 7)* | Hard | [✓](../DSA/Hard/0410_split_array_largest_sum.ipynb) | TKNP trên đáp án + kiểm tra tham lam; cũng giải được bằng QHĐ. |
| Nâng cao (kiểm tra, chưa mở) | [32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard | [✓](../DSA/Hard/0032_longest_valid_parentheses.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Ngăn xếp chỉ số hoặc QHĐ. |
| Nâng cao (kiểm tra, chưa mở) | [1235. Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard · 2022 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |
| Nâng cao (kiểm tra, chưa mở) | [2050. Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | Hard · 2084 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S25 · QHĐ cái túi / đổi tiền

*Ngày 6 · Tiên quyết của schema: S24*

**Bài neo: [322. Coin Change](https://leetcode.com/problems/coin-change/)** — Medium · notebook [✓](../DSA/Medium/0322_coin_change.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** Cái túi không giới hạn, tối thiểu số món: dp[x] = min(dp[x − c] + 1)
- **Lý do chọn:** Là đối chứng kinh điển với tham lam (mệnh giá 1, 3, 4). Khuôn chuẩn của cái túi không giới hạn.
- **Kiến thức tiên quyết:** S24; S23 (để so sánh)
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [279. Perfect Squares](https://leetcode.com/problems/perfect-squares/) | Medium | [✓](../DSA/Medium/0279_perfect_squares.ipynb) | Cùng khuôn với 322; 'đồng xu' là các số chính phương. |
| Biến thể (mở rộng) | [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | [✓](../DSA/Medium/0416_partition_equal_subset_sum.ipynb) | Cái túi 0-1 kiểu đúng/sai; duyệt sức chứa từ lớn về nhỏ. |
| Biến thể (mở rộng) | [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | [✓](../DSA/Medium/0518_coin_change_ii.ipynb) | Đếm **tổ hợp**: vòng ngoài là đồng xu. |
| Đối chứng (ranh giới) | [377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) | Medium | [✓](../DSA/Medium/0377_combination_sum_iv.ipynb) | Đếm **hoán vị**: vòng ngoài là tổng. Đối chứng với 518 và với 39 (quay lui liệt kê). |
| Nhận diện (plan-only) | [494. Target Sum](https://leetcode.com/problems/target-sum/) | Medium | [✓](../DSA/Medium/0494_target_sum.ipynb) | Nhận diện: gán dấu +/− → quy về cái túi 0-1 đếm cách. |

### S26 · QHĐ 2 chiều: lưới và hai chuỗi

*Ngày 6 · Tiên quyết của schema: S24*

**Bài neo: [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)** — Medium · notebook [✓](../DSA/Medium/1143_longest_common_subsequence.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** QHĐ 2 chiều trên tiền tố hai chuỗi: dp[i][j]
- **Lý do chọn:** Khuôn gốc của cả họ bài hai chuỗi (edit distance, supersequence, distinct subsequences).
- **Kiến thức tiên quyết:** S24
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | [✓](../DSA/Medium/0064_minimum_path_sum.ipynb) | QHĐ trên lưới, đi phải/xuống. |
| Củng cố (đồng cấu) | [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | [✓](../DSA/Medium/0072_edit_distance.ipynb) | Cùng bảng dp; ba phép biến đổi thay cho hai nhánh. |
| Nhận diện (plan-only) | [516. Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) | Medium | [✓](../DSA/Medium/0516_longest_palindromic_subsequence.ipynb) | Nhận diện: 'dãy con đối xứng dài nhất' → dp trên đoạn [i, j] (hoặc LCS của s với chuỗi đảo ngược). |
| Nhận diện (plan-only) | [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium | [✓](../DSA/Medium/0097_interleaving_string.ipynb) | Nhận diện: dp[i][j] = đã dùng i ký tự của s1 và j ký tự của s2. |
| Nâng cao (kiểm tra, chưa mở) | [115. Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | Hard | [✓](../DSA/Hard/0115_distinct_subsequences.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Đếm số cách; trạng thái giống LCS. |
| Nâng cao (kiểm tra, chưa mở) | [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | [✓](../DSA/Hard/0010_regular_expression_matching.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). QHĐ hai chuỗi với '*'. |
| Nâng cao (kiểm tra, chưa mở) | [1092. Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence/) | Hard · 1976 | — | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Chưa có notebook. |

### S27 · Dãy con tăng dài nhất (LIS)

*Ngày 6 · Tiên quyết của schema: S24, S06*

**Bài neo: [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)** — Medium · notebook [✓](../DSA/Medium/0300_longest_increasing_subsequence.ipynb) · NC150 · B75

- **Dạng và kiến thức đại diện:** LIS: QHĐ O(n²) rồi O(n log n) bằng bisect
- **Lý do chọn:** Một bài dạy được cả QHĐ lẫn ứng dụng tìm kiếm nhị phân.
- **Kiến thức tiên quyết:** S24, S06
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Củng cố (đồng cấu) | [1048. Longest String Chain](https://leetcode.com/problems/longest-string-chain/) | Medium · 1599 | [✓](../DSA/Medium/1048_longest_string_chain.ipynb) | Sắp theo độ dài + dp trên từ đứng trước (dùng bảng băm thay cho vòng lặp). |
| Đối chứng (ranh giới) | [646. Maximum Length of Pair Chain](https://leetcode.com/problems/maximum-length-of-pair-chain/) | Medium | [✓](../DSA/Medium/0646_maximum_length_of_pair_chain.ipynb) | Tham lam theo đầu mút phải (giống 435) cũng đúng: luyện câu hỏi 'tham lam hay QHĐ?'. |
| Nâng cao (kiểm tra, chưa mở) | [354. Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/) | Hard | [✓](../DSA/Hard/0354_russian_doll_envelopes.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Sắp xếp hai chiều + LIS. |

### S28 · QHĐ máy trạng thái

*Ngày 7 · Tiên quyết của schema: S24*

**Bài neo: [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)** — Medium · notebook [✓](../DSA/Medium/0309_best_time_to_buy_and_sell_stock_with_cooldown.ipynb) · NC150

- **Dạng và kiến thức đại diện:** Máy trạng thái 3 trạng thái (đang giữ / vừa bán / nghỉ)
- **Lý do chọn:** Dạy kỹ năng 'thêm một chiều trạng thái' bằng sơ đồ chuyển trạng thái.
- **Kiến thức tiên quyết:** S24
- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)

| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |
|---|---|---|---|---|
| Khởi động | [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | [✓](../DSA/Easy/0121_best_time_to_buy_and_sell_stock.ipynb) | Giữ giá mua nhỏ nhất từ đầu đến nay. |
| Củng cố (đồng cấu) | [714. Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | Medium | [✓](../DSA/Medium/0714_best_time_to_buy_and_sell_stock_with_transaction_fee.ipynb) | Cùng máy trạng thái: 2 trạng thái + phí giao dịch. |
| Đối chứng (ranh giới) | [122. Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Medium | [✓](../DSA/Medium/0122_best_time_to_buy_and_sell_stock_ii.ipynb) | Không giới hạn số giao dịch thì tham lam (cộng mọi đoạn tăng) là đủ. |
| Nâng cao (kiểm tra, chưa mở) | [123. Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) | Hard | [✓](../DSA/Hard/0123_best_time_to_buy_and_sell_stock_iii.ipynb) | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). Máy trạng thái với tối đa 2 giao dịch. |

---

## 5. Bài Ghép — Hard mở đầu

9 bài Ghép được chọn để phủ các **cặp kỹ thuật hay gặp nhất trong Hard mở đầu** (Phần 2, mục 2.4). Cụ thể: Greedy + Sorting +
Heap (630), Sliding Window + Hash (76), Monotonic Stack (84, 42), DFS + Tree (124), Trie + Backtracking (212), BFS + Graph
(127), Binary Search + Greedy / DP (410), Graph + Topological Sort / Memoization (329). Cùng với bài neo Hard 239 (Monotonic Queue +
Sliding Window), tổng cộng có 10 bài Hard được luyện.

| Ngày | Bài | Độ khó · rating | Ghép các schema | Notebook | Ý chính |
|---|---|---|---|---|---|
| 2 | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | S04 + S01 | [✓](../DSA/Hard/0076_minimum_window_substring.ipynb) | Cửa sổ ngắn nhất + Counter + biến 'đủ bao nhiêu loại ký tự'. |
| 3 | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | S03 / S09 / S02 | [✓](../DSA/Hard/0042_trapping_rain_water.ipynb) | Hai con trỏ + giá trị lớn nhất hai phía (còn có cách prefix max và ngăn xếp đơn điệu). |
| 4 | [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | S09 | [✓](../DSA/Hard/0084_largest_rectangle_in_histogram.ipynb) | Biên nhỏ hơn gần nhất ở hai phía → diện tích lớn nhất. |
| 5 | [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | S13 (+ tư duy QHĐ) | [✓](../DSA/Hard/0124_binary_tree_maximum_path_sum.ipynb) | Từ dưới lên: trả về nhánh tốt nhất, cập nhật đường đi qua nút. |
| 7 | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | S19 + S01 | [✓](../DSA/Hard/0127_word_ladder.ipynb) | BFS trên không gian trạng thái (mỗi từ là một đỉnh). |
| 7 | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | S16 + S17 | [✓](../DSA/Hard/0212_word_search_ii.ipynb) | S16 + S17: trie cắt tỉa cho quay lui trên lưới. |
| 7 | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard | S19 + S20 / S24 | [✓](../DSA/Hard/0329_longest_increasing_path_in_a_matrix.ipynb) | QHĐ trên DAG ẩn trong lưới (DFS có nhớ hoặc tô-pô). |
| 7 | [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Hard | S07 + S23 (hoặc S24) | [✓](../DSA/Hard/0410_split_array_largest_sum.ipynb) | TKNP trên đáp án + kiểm tra tham lam; cũng giải được bằng QHĐ. |
| 7 | [630. Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) | Hard | S05 + S23 + S12 | [✓](../DSA/Hard/0630_course_schedule_iii.ipynb) | S05 + S23 + S12: sắp theo hạn chót + heap để bỏ khóa học dài nhất. |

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

| Từ ngày | Bài | Độ khó | Schema đúng (ẩn khi làm) | Dấu hiệu cần nhận ra |
|---|---|---|---|---|
| 1 | [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | S01 | 'đã xuất hiện chưa' trong nhiều nhóm (hàng, cột, ô 3×3). |
| 1 | [974. Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | S02 | 'chia hết cho k' → tiền tố mod k + đếm. |
| 1 | [881. Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Medium | S03 | sắp xếp + ghép người nặng nhất với người nhẹ nhất. |
| 1 | [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | S04 | cửa sổ **cố định** + so khớp Counter. |
| 2 | [1094. Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium | S05 | 'có lúc nào vượt sức chứa' → sự kiện +1/−1 (quét) hoặc mảng hiệu. |
| 2 | [1288. Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Medium | S05 | khoảng bị bao bởi khoảng khác → sắp theo (đầu tăng, cuối giảm). |
| 2 | [763. Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | S23 | lần xuất hiện cuối cùng của mỗi chữ + mở rộng biên. |
| 2 | [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | S06 | ma trận 2D thực chất là một mảng đã sắp xếp. |
| 2 | [1552. Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls/) | Medium | S07 | 'lớn nhất của khoảng cách nhỏ nhất' → TKNP trên đáp án theo chiều ngược lại. |
| 2 | [71. Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | S08 | '..' là pop, tên thư mục là push. |
| 3 | [503. Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium | S09 | phần tử lớn hơn kế tiếp trên mảng vòng (duyệt 2n). |
| 6 | [1696. Jump Game VI](https://leetcode.com/problems/jump-game-vi/) | Medium | S10 | QHĐ lấy max của k trạng thái trước → deque. |
| 3 | [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | S11 | hai con trỏ cách nhau n bước. |
| 3 | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | S12 | đếm + top-k (heap hoặc bucket sort O(n)). |
| 3 | [338. Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | S18 | bits[i] = bits[i >> 1] + (i & 1), thao tác bit kết hợp QHĐ sơ khai. |
| 3 | [191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | S18 | n & (n − 1) xóa bit 1 thấp nhất. |
| 4 | [437. Path Sum III](https://leetcode.com/problems/path-sum-iii/) | Medium | S13 | DFS + prefix sum trên đường đi (ghép S13 + S02). |
| 4 | [111. Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy | S14 | BFS dừng ở lá đầu tiên gặp được = đường ngắn nhất. |
| 4 | [701. Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | Medium | S15 | chèn theo hướng so sánh. |
| 4 | [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | S17 | liệt kê mọi cách cắt chuỗi thành các palindrome. |
| 5 | [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | S19 | diện tích thành phần liên thông lớn nhất. |
| 5 | [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | S20 | trả về thứ tự học hợp lệ. |
| 5 | [1319. Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | Medium | S21 | số thành phần − 1 = số dây cần nối thêm. |
| 5 | [1514. Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) | Medium | S22 | nhân xác suất, tìm đường lớn nhất. |
| 6 | [91. Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | S24 | đếm số cách giải mã (giống leo cầu thang có điều kiện). |
| 6 | [494. Target Sum](https://leetcode.com/problems/target-sum/) | Medium | S25 | gán dấu +/− → quy về cái túi 0-1 đếm cách. |
| 6 | [516. Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) | Medium | S26 | 'dãy con đối xứng dài nhất' → dp trên đoạn [i, j] (hoặc LCS của s với chuỗi đảo ngược). |
| 6 | [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium | S26 | dp[i][j] = đã dùng i ký tự của s1 và j ký tự của s2. |

---

## 7. Bài tùy chọn

Chỉ làm khi **mọi bài chính trong ngày đã qua cổng**, hoặc trong tuần duy trì sau 7 ngày. Mỗi bài đều có ý riêng nhưng không bắt
buộc để đạt mục tiêu Hard mở đầu.

| Schema | Bài | Độ khó | Vì sao đáng làm nếu dư thời gian |
|---|---|---|---|
| S01 | [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Dùng set và chỉ bắt đầu đếm từ đầu dãy (x−1 không có trong set), nên tổng là O(n) khấu hao. Luyện lập luận độ phức tạp. |
| S02 | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Tích tiền tố × tích hậu tố, không dùng phép chia. Mở rộng từ 'tiền tố' sang 'tiền tố + hậu tố'. |
| S04 | [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | Trạng thái phức tạp hơn (maxFreq), bất biến tinh tế. |
| S23 | [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | Tham lam theo 'tầng phủ' (giống BFS theo tầng). Là kiểu tham lam không cần sắp xếp. |
| S23 | [134. Gas Station](https://leetcode.com/problems/gas-station/) | Medium | Lập luận 'nếu thiếu xăng thì đặt lại điểm xuất phát'. |
| S06 | [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | Thêm một tầng suy luận: nửa nào đang được sắp xếp. |
| S07 | [1482. Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Medium · 1945 | Nhận diện: 'ngày nhỏ nhất để đủ m bó hoa'. |
| S08 | [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | Ngăn xếp giữ toán hạng đang chờ, là nền cho các bài máy tính biểu thức. |
| S08 | [155. Min Stack](https://leetcode.com/problems/min-stack/) | Medium | Thiết kế: ngăn xếp phụ giữ giá trị nhỏ nhất. |
| S11 | [143. Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | **Tổng hợp** ba kỹ năng con: tìm điểm giữa (nhanh–chậm), đảo nửa sau, trộn xen kẽ. |
| S11 | [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | S01 + S11: danh sách liên kết đôi + bảng băm, bài thiết kế kinh điển. |
| S11 | [142. Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | Nhanh–chậm + chứng minh vị trí bắt đầu chu trình. |
| S12 | [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | Heap + tham lam mô phỏng theo chu kỳ. Bước đệm cho 630. |
| S13 | [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | Hàm trả về **nút** thay vì số; lập luận theo từng trường hợp. |
| S13 | [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | Chia để trị + bảng băm vị trí trong mảng duyệt giữa. |
| S15 | [235. Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | Tận dụng thứ tự của BST để đi một đường O(h). Đối chứng với 236 (cây nhị phân thường). |
| S17 | [90. Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | Đầu vào có phần tử trùng: sắp xếp + bỏ qua phần tử giống phần tử trước. |
| S19 | [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | Đảo chiều: tìm kiếm ngược từ biên vào trong. |
| S20 | [802. Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Medium | Đảo chiều cạnh + Kahn, hoặc DFS ba màu. |
| S21 | [721. Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | DSU trên chuỗi (email) + gom nhóm bằng bảng băm. |
| S21 | [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium · 1857 | Kruskal = sắp xếp cạnh (S05) + DSU (S21). |
| S22 | [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | Giới hạn số chặng làm Dijkstra thuần sai → Bellman-Ford / BFS theo tầng. Dạy **ranh giới** của Dijkstra. |
| S24 | [213. House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | Mảng vòng → chạy House Robber hai lần. |
| S24 | [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | Phải giữ cả giá trị lớn nhất và nhỏ nhất vì có số âm. |

---

## 8. Kho Hard dự bị (đề kiểm tra, không luyện trước)

Các bài dưới đây **không được mở đề, không đọc notebook** trong 7 ngày học. Phần 5 sẽ dùng chúng làm:
- đề thi thử ngày 7;
- bài kiểm tra chuyển giao ở ngày 14 và ngày 30.

Đây là cách duy nhất để biết người học *thật sự* giải được bài mới, hay chỉ nhớ lời giải đã luyện. 5 bài cuối chưa có notebook;
có thể dùng nếu repo bổ sung notebook sau này, hoặc dùng làm bài thử thách tự chấm bằng LeetCode.

| Bài | Độ khó · rating | Schema cần dùng | Notebook | Ghi chú |
|---|---|---|---|---|
| [51. N-Queens](https://leetcode.com/problems/n-queens/) | Hard | S17 | [✓](../DSA/Hard/0051_n_queens.ipynb) | Quay lui + cắt tỉa (cột, hai đường chéo) |
| [32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard | S08 + S24 | [✓](../DSA/Hard/0032_longest_valid_parentheses.ipynb) | Ngăn xếp chỉ số hoặc QHĐ |
| [354. Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/) | Hard | S05 + S27 | [✓](../DSA/Hard/0354_russian_doll_envelopes.ipynb) | Sắp xếp hai chiều + LIS |
| [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | S22 / S07 + S19 / S21 | [✓](../DSA/Hard/0778_swim_in_rising_water.ipynb) | Ba cách: Dijkstra minimax, TKNP + BFS, DSU |
| [123. Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) | Hard | S28 | [✓](../DSA/Hard/0123_best_time_to_buy_and_sell_stock_iii.ipynb) | Máy trạng thái với tối đa 2 giao dịch |
| [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | S12 | [✓](../DSA/Hard/0295_find_median_from_data_stream.ipynb) | Hai heap giữ hai nửa dữ liệu để lấy trung vị |
| [862. Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | S10 + S02 | [✓](../DSA/Hard/0862_shortest_subarray_with_sum_at_least_k.ipynb) | Prefix sum + deque đơn điệu |
| [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | S11 + S12 | [✓](../DSA/Hard/0023_merge_k_sorted_lists.ipynb) | Trộn k danh sách bằng heap |
| [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | S11 | [✓](../DSA/Hard/0025_reverse_nodes_in_k_group.ipynb) | Đảo từng nhóm k nút |
| [115. Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | Hard | S26 | [✓](../DSA/Hard/0115_distinct_subsequences.ipynb) | Đếm số cách; trạng thái giống LCS |
| [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | S26 | [✓](../DSA/Hard/0010_regular_expression_matching.ipynb) | QHĐ hai chuỗi với '*' |
| [2302. Count Subarrays With Score Less Than K](https://leetcode.com/problems/count-subarrays-with-score-less-than-k/) | Hard · 1808 | S04 + S02 | — | Chưa có notebook |
| [1235. Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard · 2022 | S05 + S24 + S06 | — | Chưa có notebook |
| [2050. Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | Hard · 2084 | S20 + S24 | — | Chưa có notebook |
| [1579. Remove Max Number of Edges to Keep Graph Fully Traversable](https://leetcode.com/problems/remove-max-number-of-edges-to-keep-graph-fully-traversable/) | Hard · 2131 | S21 | — | Chưa có notebook |
| [1092. Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence/) | Hard · 1976 | S26 | — | Chưa có notebook |

---

## 9. Thống kê và kiểm tra độ bao phủ

| Chỉ số | Giá trị |
|---|---|
| Bài chính (khởi động + neo + củng cố + biến thể + đối chứng + ghép) | **91** |
| …theo vai trò | khởi động 9 · neo 30 · củng cố 28 · biến thể 11 · đối chứng 4 · ghép 9 |
| …theo độ khó | Easy 18 · Medium 63 · Hard 10 |
| …đã có notebook trong repo | 91/91 |
| …thuộc NeetCode 150 / Blind 75 | 61 / 35 |
| …có rating (bài thi đấu) | 9 bài, trung vị 1655 |
| Kho nhận diện (plan-only) | 28 bài × 5 phút ≈ 2,3 giờ |
| Tùy chọn | 24 bài |
| Kho Hard dự bị (không luyện trước) | 16 bài |
| Thời gian ước tính cho bài chính | ≈ 49,0 giờ (neo: Easy 30′ / Medium 50′ / Hard 70′; bài khác: 12′ / 25′ / 45′; ghép Hard 50′; khởi động 8′) |
| Phân bổ theo ngày (giờ) | N1: 6,4 · N2: 6,9 · N3: 6,9 · N4: 7,2 · N5: 7,9 · N6: 7,8 · N7: 6,0 |
| Lộ trình tối thiểu (bỏ khởi động và biến thể) | 71 bài ≈ 43,2 giờ · N1: 5,2 · N2: 6,8 · N3: 6,3 · N4: 6,2 · N5: 7,1 · N6: 5,8 · N7: 5,8 |
| Nhãn kỹ thuật được bài chính bao phủ | 44 nhãn |
| Bài trong 3.626 bài có nhãn mà mọi nhãn kỹ thuật đều đã gặp trong bài chính | Easy 752/805 (93%) · Medium 1697/1918 (88%) · Hard 634/903 (70%) |
| Nhãn kỹ thuật thuộc T1 nhưng không có trong bài chính | Bipartite Graph, Boyer-Moore Voting, Bubble Sort, Bucket Sort, Counting Sort, Doubly-Linked List, Floyd Cycle Detection, Hash Function, Heap, Kosaraju, Lowest Common Ancestor, Merge Sort, Newton's Method, Radix Sort, Sort, Tarjan, Timsort |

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
