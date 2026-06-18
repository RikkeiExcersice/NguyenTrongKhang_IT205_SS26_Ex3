from abc import ABC, abstractmethod

# ==========================================
# 3. THIẾT KẾ CÁC LỚP ĐỐI TƯỢNG (CLASS DESIGN)
# ==========================================

class Champion(ABC):
    """
    Lớp cơ sở trừu tượng đại diện cho một quân cờ (Champion) trong game.
    Không thể khởi tạo trực tiếp lớp này.
    """
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        
        # Bẫy 2: Xử lý chỉ số âm hoặc bằng 0
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        """Phương thức trừu tượng tính sát thương kỹ năng. Bắt buộc lớp con phải ghi đè."""
        pass

    def get_combat_power(self) -> float:
        """Tính điểm chiến lực tổng hợp của quân cờ: HP + (Sát thương kỹ năng * 1.5)"""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử + để tính tổng chiến lực đội hình (hỗ trợ cộng dồn với số hoặc tướng)"""
        if isinstance(other, Champion):
            # Nếu cộng 2 đối tượng Champion với nhau: trả về tổng chiến lực (dạng số)
            current_val = self.get_combat_power() if isinstance(self, Champion) else self
            return current_val + other.get_combat_power()
        elif isinstance(other, (int, float)):
            # Phục vụ trường hợp cộng dồn giá trị số (ví dụ khởi tạo từ 0)
            current_val = self.get_combat_power() if isinstance(self, Champion) else self
            return current_val + other
        return NotImplemented

    def __radd__(self, other):
        """Hỗ trợ toán tử cộng đảo ngược khi số hạng đầu tiên là số (ví dụ: 0 + Champion)"""
        return self.__add__(other)

    def __gt__(self, other) -> bool:
        """Nạp chồng toán tử > để so sánh điểm chiến lực giữa 2 quân cờ"""
        if not isinstance(other, Champion):
            return NotImplemented
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    """Lớp cụ thể đại diện cho hệ Chiến binh (Warrior)"""
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self) -> float:
        """Ghi đè: Sát thương kỹ năng = base_atk * 2 + shield_bonus"""
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """Lớp cụ thể đại diện cho hệ Pháp sư (Mage)"""
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        """Ghi đè: Sát thương kỹ năng = base_atk * ability_power"""
        return self.base_atk * self.ability_power

# ==========================================
# 4. QUẢN LÝ NGHIỆP VỤ HỆ THỐNG (FUNCTIONS)
# ==========================================

def display_pool(pool: dict):
    """Chức năng 1: Hiển thị bể tướng hiện có"""
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<8} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
    print("-" * 85)
    for c in pool.values():
        class_name = c.__class__.__name__
        specific_stat = f"Armor: {c.shield_bonus}" if class_name == "Warrior" else f"AP: {c.ability_power}"
        print(f"{c.champion_id:<8} | {c.name:<18} | {class_name:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {specific_stat:<15} | {c.get_combat_power():.0f}")
    print("-" * 85)


def add_champion(pool: dict):
    """Chức năng 2: Thêm quân cờ mới"""
    print("\n--- TẠO TƯỚNG MỚI ---")
    print("1. Warrior (Chiến binh)")
    print("2. Mage (Pháp sư)")
    choice = input("Chọn hệ tướng (1-2): ").strip()
    
    if choice not in ['1', '2']:
        print("Lựa chọn hệ không hợp lệ!")
        return

    c_id = input("Nhập mã tướng: ").strip().upper()
    
    # Bẫy 4: Kiểm tra trùng mã tướng
    if c_id in pool:
        print(f"Lỗi: Mã tướng [{c_id}] đã tồn tại trong bể tướng!")
        return

    name = input("Nhập tên tướng: ").strip()
    
    # Xử lý ngoại lệ khi nhập số lẻ/chữ từ bàn phím
    try:
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))
        
        if choice == '1':
            shield = int(input("Nhập Armor (Shield Bonus): "))
            new_champ = Warrior(c_id, name, hp, atk, shield)
            system_type = "Warrior"
        else:
            ap = float(input("Nhập hệ số phép thuật (AP): "))
            new_champ = Mage(c_id, name, hp, atk, ap)
            system_type = "Mage"
            
        pool[c_id] = new_champ
        print(f"\nThêm tướng {system_type} thành công!")
        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")
        
    except ValueError:
        print("Lỗi dữ liệu: Vui lòng nhập đúng định dạng số cho các chỉ số!")


def compare_champions(pool: dict):
    """Chức năng 3: So sánh sức mạnh 2 quân cờ"""
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    # Bẫy 3: Mã tướng không tồn tại
    if id1 not in pool:
        print(f"Mã tướng [{id1}] không hợp lệ!")
        return
    if id2 not in pool:
        print(f"Mã tướng [{id2}] không hợp lệ!")
        return

    c1 = pool[id1]
    c2 = pool[id2]

    print("\nThông tin so sánh:")
    print(f"{c1.champion_id} - {c1.name} | Hệ: {c1.__class__.__name__} | Chiến lực: {c1.get_combat_power():.0f}")
    print(f"{c2.champion_id} - {c2.name} | Hệ: {c2.__class__.__name__} | Chiến lực: {c2.get_combat_power():.0f}")
    
    # Sử dụng nạp chồng toán tử > để so sánh
    if c1 > c2:
        print(f"Kết quả: {c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
    elif c2 > c1:
        print(f"Kết quả: {c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
    else:
        print(f"Kết quả: Hai quân cờ có sức mạnh ngang nhau.")


def calculate_team_power(pool: dict):
    """Chức năng 4: Tính tổng chiến lực Đội Hình Ra Sân"""
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    
    # Tách chuỗi và làm sạch khoảng trắng
    id_list = [i.strip().upper() for i in raw_input.split(",") if i.strip()]
    
    if not id_list:
        print("Đội hình trống!")
        return

    print("\nDanh sách đội hình:")
    total_power = 0 # Giá trị khởi tạo dạng số
    count = 1
    
    for c_id in id_list:
        # Bẫy 3: Mã tướng không tồn tại -> bỏ qua không làm sập nguồn
        if c_id not in pool:
            print(f"Mã tướng [{c_id}] không hợp lệ, bỏ qua!")
            continue
        
        champ = pool[c_id]
        print(f"{count}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power():.0f}")
        
        # Sử dụng nạp chồng toán tử + để cộng dồn trực tiếp thực thể đối tượng
        total_power = total_power + champ
        count += 1

    print(f"Tổng chiến lực đội hình: {total_power:.0f}")


# ==========================================
# THIẾT LẬP VÒNG LẶP CHÍNH (MAIN LOOP)
# ==========================================

def main():
    # Bẫy 1: Thử nghiệm khởi tạo trực tiếp lớp trừu tượng (Sẽ quăng lỗi nếu mở comment)
    # try:
    #     test = Champion("TEST", "Fail", 100, 100)
    # except TypeError as e:
    #     print(f"[Hệ thống bảo vệ] Không thể tạo Champion trực tiếp: {e}")

    # Khởi tạo bể tướng ban đầu theo yêu cầu
    champion_pool = {
        "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
    }

    while True:
        print("\n========== RIKKEI RPG - AUTO-BATTLER MANAGER ==========")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh sức mạnh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_pool(champion_pool)
        elif choice == '2':
            add_champion(champion_pool)
        elif choice == '3':
            compare_champions(champion_pool)
        elif choice == '4':
            calculate_team_power(champion_pool)
        elif choice == '5':
            print("\nCảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5!")

if __name__ == "__main__":
    main()