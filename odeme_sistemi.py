# 1)Fiyat hesaplama stratejisi (strategy pattern) farklı fiyat hesaplama yöntemleri -indirimsiz - öğrenci indirimi -black friday indirimi aynı arayüzü kullanmalı. hesaplama yöntemi kolayca değiştirilebilir olmalı eski kodu bozmadan yeni stratejiler eklenebilmeli
# 2) Ödeme Yöntemi Fabrikası (Factory Pattern) Kullanıcı seçimine göre şu ödeme yöntemlerinden biri oluşturulmalı: Kredi kartı PayPa (İsterseniz ekstra yöntemekleyebilirsiniz) Nesne oluşturma işlemi tek bir Factorysınıfının içinde olmalı Yeni ödeme yöntemleri eklemek mevcut kodu bozmamalı
# 3) Tekil Logger (Singleton Pattern) Sistemde kullanılacak logger'ın tek birinstance olması gerekiyo Tüm sistem aynı logger'ı kullanmalı Logger ödeme ve fiyat hesaplama ile ilgili bilgileri yazmalı
# 4) Sistemin Çalışması Kullanıcı sisteme: fiyat ödeme yöntemi (card/paypal/ ... ) fiyat hesaplama stratejisi(indirimsiz/oğrenci/ ...gönderir Sistem: a)Strateji ile fiyatı hesaplar b.Factory ile ödeme yöntemini c.Singleton logger ile tüm adımları loglar d.Ödemeyi tamamlar/indows'u
from typing import Protocol

class FiyatStratejisi(Protocol):
    def fiyat_hesapla(self, fiyat: float) -> float:
        ...

class IndirimsizFiyat:
    def fiyat_hesapla(self, fiyat: float) -> float:
        return fiyat

class OgrenciIndirimi:
    def fiyat_hesapla(self, fiyat: float) -> float:
        return fiyat * 0.8

class BlackFridayIndirimi:
    def fiyat_hesapla(self, fiyat: float) -> float:
        return fiyat * 0.5
    
class OdemeYontemi(Protocol):
    def ode(self, tutar: float) -> None:
        ...

class KrediKarti:
    def ode(self, tutar: float) -> None:
        print(f"Kredi Kartı ile {tutar} TL ödendi")

class PayPal:
    def ode(self, tutar: float) -> None:
        print(f"PayPal ile {tutar} TL ödendi")

class OdemeYontemiFabrikasi:
    def olustur(self, secim: str) -> OdemeYontemi:
        if secim == "kredi_karti":
            return KrediKarti()
        elif secim == "paypal":
            return PayPal()
        else:
            raise ValueError("Geçersiz ödeme yöntemi")
       
       
class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def log(self, mesaj: str) -> None:
        print(f"[LOG] {mesaj}")


 
class OdemeSistemi:
    def __init__(
        self,
        fiyat: float,
        odeme_yontemi: str,
        fiyat_stratejisi: FiyatStratejisi
    ):
        self.fiyat = fiyat
        self.fiyat_stratejisi = fiyat_stratejisi
        self.odeme = OdemeYontemiFabrikasi.create(odeme_yontemi)
        self.logger = Logger()

  
def process_order(price: float, method: str, strategy: FiyatStratejisi):
    logger = Logger()

    logger.log("Sipariş işlenmeye başladı")

    final_price = strategy.fiyat_hesapla(price)
    logger.log(f"Hesaplanan fiyat: {final_price}")

    payment = OdemeYontemiFabrikasi().olustur(method)
   
    payment.ode(final_price)
    logger.log("ödeme tamamlandı")

if __name__ == "__main__":

    process_order(
        price=100.0,
        method="paypal",
        strategy=OgrenciIndirimi()
    )

    process_order(
        price=200.0,
        method="kredi_karti",
        strategy=BlackFridayIndirimi()
    )

    process_order(
        price=200.0,
        method="kredi_karti",
        strategy=IndirimsizFiyat()
    )


        