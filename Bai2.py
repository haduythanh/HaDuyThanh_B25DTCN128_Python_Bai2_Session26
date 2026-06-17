"""
    Dùng thư viện ABC Lớp cha trở thành lớp trừu tượng nghiêm ngặt
"""
from abc import ABC, abstractmethod

class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def stealth_kill(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN KIỂM TRA ---
try:
    assassin = Assassin() 
except TypeError as e:
    print(f"❌ LỖI HỆ THỐNG: Không thể tạo tướng Assassin! Lý do: {e}")
