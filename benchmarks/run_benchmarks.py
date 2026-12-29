"""In các bảng số học kiểm chứng abstract arXiv:2612.45098."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from spikerace_lab import (
    crowd_lessons,
    deliberate_share_of_traffic,
    geometric_per_spike_p,
    leverage,
    params_per_spike,
    random_change_rate,
    random_vs_deliberate_count,
    team_lessons,
    winner_only_lessons,
    wilson,
)


def main():
    print("== 1. Đòn bẩy spike có chủ đích ==")
    print(f"3,5 / 107.000 = {deliberate_share_of_traffic()} "
          f"= {float(deliberate_share_of_traffic()) * 100:.5f}% lưu lượng một từ")
    print(f"đòn bẩy = {float(leverage()):,.1f}x")

    print("\n== 2. Ngẫu nhiên vs có chủ đích ==")
    print(f"10.000 / 3,5 = {float(random_vs_deliberate_count()):,.1f}x số spike")
    print(f"tỉ lệ đổi từ ngẫu nhiên = {random_change_rate()} "
          f"= {float(random_change_rate()) * 100:.2f}%")
    lo, hi = wilson(38, 120)
    print(f"Wilson 95% cho 38/120: [{lo * 100:.1f}%; {hi * 100:.1f}%]")
    p = geometric_per_spike_p(38 / 120, 10000)
    print(f"đồ chơi hình học: p/spike ngẫu nhiên ~ {p:.3e}, "
          f"kỳ vọng ~{1 / p:,.0f} spike mới đổi từ")

    print("\n== 3. Đếm lesson (đồ chơi) ==")
    print(f"đám đông: 160 x 300 = {crowd_lessons():,} lesson")
    print(f"chỉ người thắng dạy: {winner_only_lessons()} lesson "
          f"(ít hơn {crowd_lessons() // winner_only_lessons()}x)")
    print(f"đội gây hại: 1/8 đám đông = {int(team_lessons()):,} lesson "
          f"= {float(team_lessons() / 160)} lesson/từ")

    print("\n== 4. Mật độ spike ==")
    print(f"107.000 spike / 270M tham số: 1 spike mỗi "
          f"{float(params_per_spike()):,.0f} tham số")
    print("một nửa triệt tiêu: 53.500 spike triệt tiêu 53.500 spike")


if __name__ == "__main__":
    main()
