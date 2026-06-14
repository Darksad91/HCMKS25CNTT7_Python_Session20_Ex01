player_stats_list = [
    ("Faker",     "10", "2",  "8"),
    ("ShowMaker", "15", "0",  "10"),
    ("Chovy",     "12", "ba", "5")
]


def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Tính chỉ số KDA theo công thức chuẩn: (Kills + Assists) / Deaths.
    Hàm này chỉ chịu trách nhiệm tính toán thuần túy (Single Responsibility).
    Lỗi ZeroDivisionError sẽ được để nguyên để tầng gọi hàm xử lý.
    """
    return (kills + assists) / deaths


def display_kda_rankings(player_stats_list: list):
    """
    Duyệt danh sách tuyển thủ, ép kiểu dữ liệu, tính KDA và hiển thị kết quả.
    Xử lý các trường hợp ngoại lệ để hệ thống không bị sập.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_record in player_stats_list:
        player_name   = player_record[0]
        kills_str     = player_record[1]
        deaths_str    = player_record[2]
        assists_str   = player_record[3]

        try:
            kills   = int(kills_str)
            deaths  = int(deaths_str)
            assists = int(assists_str)

            kda = calculate_kda(kills, deaths, assists)

            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.2f}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {player_name}: KDA Hoàn hảo (Perfect Game)!")

        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi dữ liệu không hợp lệ!")



display_kda_rankings(player_stats_list)
player_stats_list = [
    ("Faker",     "10", "2",  "8"),
    ("ShowMaker", "15", "0",  "10"),
    ("Chovy",     "12", "ba", "5")
]


def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Tính chỉ số KDA theo công thức chuẩn: (Kills + Assists) / Deaths.
    Hàm này chỉ chịu trách nhiệm tính toán thuần túy (Single Responsibility).
    Lỗi ZeroDivisionError sẽ được để nguyên để tầng gọi hàm xử lý.
    """
    return (kills + assists) / deaths


def display_kda_rankings(player_stats_list: list):
    """
    Duyệt danh sách tuyển thủ, ép kiểu dữ liệu, tính KDA và hiển thị kết quả.
    Xử lý các trường hợp ngoại lệ để hệ thống không bị sập.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_record in player_stats_list:
        player_name   = player_record[0]
        kills_str     = player_record[1]
        deaths_str    = player_record[2]
        assists_str   = player_record[3]

        try:
            kills   = int(kills_str)
            deaths  = int(deaths_str)
            assists = int(assists_str)

            kda = calculate_kda(kills, deaths, assists)

            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.2f}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {player_name}: KDA Hoàn hảo (Perfect Game)!")

        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi dữ liệu không hợp lệ!")


display_kda_rankings(player_stats_list)