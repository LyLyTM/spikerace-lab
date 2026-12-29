"""Kiểm chứng số học các con số trong abstract arXiv:2612.45098.

Paper: "There's Something Inside Me: Racing Through a Spiking Language
Model" (Vova Zakharov, nộp 28/12/2026). Chỉ đọc abstract; module này
không tái lập Gemma 3 270M dạng spiking, trò chơi đua spike hay bất kỳ
phép mô phỏng gốc nào. Mọi mô hình "đồ chơi" đều ghi rõ là đồ chơi.

Số liệu gốc từ abstract:
- Một từ tốn khoảng 107.000 spike, một nửa triệt tiêu nửa còn lại.
- Trung vị 3,5 spike thêm vào có chủ đích làm mô hình nói từ lựa chọn
  thứ hai thay vì từ đầu; 10.000 spike đặt ngẫu nhiên chỉ đổi từ ở
  38/120 trial.
- Sau 160 từ với 300 racer đến từ theo đúng xác suất mô hình, mô hình
  vẫn viết được câu. Cùng đám racer chọn đều trong 4 từ khả dĩ nhất
  thì cùng số lesson đó làm hỏng mô hình; nhưng nếu chỉ người thắng
  mỗi từ dạy thì chọn đều vẫn lành.
- Một đội lái mô hình về từ của đội gây hại bằng 1/8 số lesson của
  đám đông, hoặc làm mô hình lặp từ yêu thích của đội.
- Neuron trên đường tới một từ hầu như không bận hơn khi học từ đó,
  kể cả sau 100 lesson.
- Chưa người nào đua toàn bộ mô hình.

Abstract không nêu: số trial đứng sau trung vị 3,5, phân phối số spike
cần thiết, định nghĩa "hỏng"/"vẫn viết được câu" (không perplexity),
số lesson tuyệt đối của đội/đám đông, hay bất kỳ số đo năng lượng/độ
trễ nào.
"""

from fractions import Fraction
import math

SPIKES_PER_WORD = 107_000          # khoảng, theo abstract
CANCEL_SHARE = Fraction(1, 2)      # một nửa triệt tiêu nửa còn lại
MEDIAN_DELIBERATE = Fraction(7, 2)  # trung vị 3,5 spike có chủ đích
RANDOM_SPIKES = 10_000
RANDOM_CHANGED = 38
RANDOM_TRIALS = 120
WORDS = 160
RACERS = 300
TOP_K_EVEN = 4
TEAM_LESSON_SHARE = Fraction(1, 8)
LESSONS_NO_BUSIER = 100
PARAMS = 270_000_000               # Gemma 3 270M


def deliberate_share_of_traffic():
    """3,5 spike có chủ đích là bao nhiêu phần lưu lượng một từ."""
    return MEDIAN_DELIBERATE / SPIKES_PER_WORD


def leverage():
    """Lưu lượng một từ gấp bao nhiêu lần số spike lật từ (trung vị)."""
    return Fraction(SPIKES_PER_WORD) / MEDIAN_DELIBERATE


def random_vs_deliberate_count():
    """10.000 spike ngẫu nhiên gấp bao nhiêu lần trung vị có chủ đích."""
    return Fraction(RANDOM_SPIKES) / MEDIAN_DELIBERATE


def random_change_rate():
    return Fraction(RANDOM_CHANGED, RANDOM_TRIALS)


def wilson(k, n, z=1.959964):
    """Khoảng Wilson 95% (đồ chơi thống kê cho tỉ lệ nhị thức)."""
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def crowd_lessons():
    """Đồ chơi đếm: 160 từ x 300 racer, mỗi lượt xong là một lesson."""
    return WORDS * RACERS


def winner_only_lessons():
    """Chỉ người thắng mỗi từ dạy: một lesson mỗi từ."""
    return WORDS


def team_lessons():
    """1/8 số lesson của đám đông (đồ chơi đếm như crowd_lessons)."""
    return crowd_lessons() * TEAM_LESSON_SHARE


def spikes_per_param():
    return Fraction(SPIKES_PER_WORD, PARAMS)


def params_per_spike():
    return Fraction(PARAMS, SPIKES_PER_WORD)


def geometric_per_spike_p(success_rate, spikes):
    """Đồ chơi: nếu mỗi spike độc lập có xác suất p gây đổi từ và
    `spikes` spike cho tỉ lệ đổi từ `success_rate`, thì p là bao nhiêu.
    Spike thật không độc lập; đây chỉ là thước đo độ lớn."""
    return 1 - (1 - success_rate) ** (1 / spikes)


def median_parity_note():
    """Trung vị 3,5 của các số nguyên đếm spike hàm ý số trial chẵn và
    hai giá trị giữa cách nhau đúng 1 (ví dụ 3 và 4)."""
    return MEDIAN_DELIBERATE.denominator == 2
