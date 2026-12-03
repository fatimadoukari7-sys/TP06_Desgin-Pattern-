
# 1. Adaptee: تخزين التاريخ بالشكل الأصلي
class Date:
    def __init__(self, date):
        self.date = date


# 2. Adapter 1: تحويل التاريخ إلى MM/DD/YYYY
class USAdapter:
    def __init__(self, date):
        # تقسيم التاريخ إلى سنة وشهر ويوم
        year, month, day = date.date.split("/")

        # ترتيب التاريخ حسب الصيغة الأمريكية
        self.date = month + "/" + day + "/" + year


# 3. Adapter 2: تحويل التاريخ إلى DD/MM/YYYY
class EuropeanAdapter:
    def __init__(ٍself, date):
        # تقسيم التاريخ إلى سنة وشهر ويوم
        year, month, day = date.date.split("/")

        # ترتيب التاريخ حسب الصيغة الأوروبية
        self.date = day + "/" + month + "/" + year


# 4. Main: البرنامج الرئيسي
def main():

    # إنشاء التاريخ الأصلي
    date = Date("2026/12/03")

    # إنشاء Adapter لكل صيغة
    us = USAdapter(date)
    eu = EuropeanAdapter(date)

    # عرض النتائج
    print("US Format:", us.date)
    print("European Format:", eu.date)


if __name__ == "__main__":
    main()
