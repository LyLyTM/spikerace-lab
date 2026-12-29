# spikerace-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract về
**đua spike xuyên mô hình ngôn ngữ spiking** (arXiv:2612.45098, Vova
Zakharov, nộp 28/12/2026). Chỉ đọc abstract; repo này **không** tái lập
Gemma 3 270M dạng spiking hay trò chơi gốc. Mọi mô hình đồ chơi đều ghi
rõ là đồ chơi.

## Bối cảnh từ abstract

- Một từ tốn khoảng **107.000 spike**, một nửa triệt tiêu nửa còn lại.
- Trung vị **3,5 spike** thêm vào có chủ đích làm mô hình nói từ lựa
  chọn thứ hai; **10.000 spike ngẫu nhiên** chỉ đổi từ ở **38/120
  trial**.
- Sau **160 từ** với **300 racer** đến từ theo đúng xác suất mô hình,
  mô hình vẫn viết được câu. Chọn đều trong **4 từ** khả dĩ nhất thì
  cùng số lesson làm hỏng mô hình — trừ khi chỉ người thắng mỗi từ dạy.
- Một đội lái mô hình gây hại bằng **1/8** số lesson của đám đông.
- Neuron trên đường tới một từ hầu như không bận hơn kể cả sau **100
  lesson**. Chưa người nào đua toàn bộ mô hình.

Abstract không nêu: số trial sau trung vị 3,5, phân phối số spike cần
thiết, định nghĩa "hỏng"/"vẫn viết được câu" (không có perplexity), số
lesson tuyệt đối, hay số đo năng lượng/độ trễ nào.

## Phát hiện

- **Đòn bẩy ~30.571x:** 3,5 spike là 7/214.000 ≈ **0,00327%** lưu lượng
  một từ. Mô hình "ồn" 107.000 spike nhưng quyết định giữa hai từ đầu
  chỉ cách nhau vài spike đặt đúng chỗ — biên quyết định mỏng hơn lưu
  lượng bốn bậc độ lớn. (107.000 là số "khoảng": làm tròn tới nghìn gần
  nhất thì đòn bẩy vẫn 30.429-30.714x.)
- **Ngẫu nhiên thua có chủ đích ~2.857x về số lượng mà vẫn thua:** 10.000
  spike ngẫu nhiên gấp 20.000/7 ≈ 2.857 lần trung vị có chủ đích, nhưng
  chỉ đổi từ 38/120 = 19/60 ≈ 31,67% trial (Wilson 95%: [24,0%;
  40,4%]). Đồ chơi hình học (spike độc lập): p ≈ 3,8e-05/spike ngẫu
  nhiên, kỳ vọng ~26.263 spike mới đổi một từ; phía có chủ đích trung
  vị 3,5 hàm ý p đồ chơi ~0,18/spike — chênh ~4.700x hiệu quả mỗi spike.
  Vị trí quan trọng hơn số lượng ba bậc độ lớn.
- **Trung vị 3,5 giấu mẫu số:** trung vị của số nguyên đếm spike bằng
  3,5 hàm ý số trial chẵn và hai giá trị giữa cách nhau đúng 1 (ví dụ 3
  và 4). Abstract không nêu số trial, nên không biết trung vị này chắc
  tới đâu, cũng không biết đuôi phân phối (có trial nào cần 100 spike
  không).
- **Đếm lesson (đồ chơi):** 160 từ × 300 racer = **48.000 lesson** đám
  đông; chỉ người thắng dạy là **160 lesson** — ít hơn đúng **300 lần**.
  Cùng một đám đông, đổi luật dạy cắt 99,67% lesson và đổi kết cục từ
  "hỏng" sang "lành" khi chọn đều top-4. Đội gây hại cần 1/8 đám đông =
  **6.000 lesson** đồ chơi, tức 37,5 lesson/từ.
- **Triệt tiêu một nửa:** 53.500 spike triệt tiêu 53.500 spike còn lại.
  Nếu triệt tiêu là đối dấu chính xác, tín hiệu ròng gần 0 so với lưu
  lượng thô — năng lượng (nếu tính theo spike) trả cho cả hai phía của
  một phép trừ. Abstract không nêu số đo năng lượng nên không kết luận
  được hiệu quả thật.
- **Mật độ spike thấp so với kích thước:** 107.000 spike/từ trên 270M
  tham số là 1 spike mỗi ~2.523 tham số (0,0396%). "Spiking" ở đây thưa
  thật — nhưng thưa không tự nó chứng minh rẻ, thiếu số đo phần cứng.
- **100 lesson không làm neuron bận hơn** — nhưng 100 chỉ bằng 1/480 số
  lesson đám đông đồ chơi (48.000). Quan sát "không bận hơn" ở quy mô
  100 không nói gì về quy mô gây hại 6.000-48.000.
- **Bằng chứng người chơi = 0:** "chưa người nào đua toàn bộ mô hình" —
  mọi con số trên là mô phỏng; độ khó/độ vui cho người thật chưa có một
  mẫu nào.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 14 test
python3 benchmarks/run_benchmarks.py       # 4 bảng số học
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the numbers in the abstract of
arXiv:2612.45098 on racing spikes through a spiking Gemma 3 270M. A
median of 3.5 well-aimed extra spikes flips the word — 0.00327% of the
~107,000 spikes a word takes, a ~30,571x leverage — while 10,000 random
spikes (2,857x as many) change the word in only 38/120 trials (Wilson
95%: 24.0-40.4%). Toy lesson counting: 160 words x 300 racers = 48,000
crowd lessons vs 160 winner-only lessons (300x fewer), and a steering
team does harm with 1/8 of the crowd, ~6,000 lessons. Half the spikes
cancel the other half, spike density is 1 per ~2,523 parameters, and no
human has raced the whole model yet, so all figures are simulation.
Toy models are labelled as toys; nothing here reproduces the original.
