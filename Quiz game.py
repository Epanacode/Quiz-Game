questions = [
    {
        "question": "Django چیست؟",
        "options": [
            "یک فریم‌ورک پایتون برای وب",
            "یک زبان برنامه‌نویسی",
            "یک پایگاه داده",
            "یک سیستم عامل"
        ],
        "answer": "یک فریم‌ورک پایتون برای وب"
    },
    {
        "question": "کدام دستور برای ایجاد یک پروژه جدید Django استفاده می‌شود؟",
        "options": [
            "django-startproject mysite",
            "django-admin startproject mysite",
            "python createproject mysite",
            "django-newproject mysite"
        ],
        "answer": "django-admin startproject mysite"
    },
    {
        "question": "کدام فایل در پروژه Django شامل تنظیمات اصلی است؟",
        "options": [
            "urls.py",
            "settings.py",
            "views.py",
            "models.py"
        ],
        "answer": "settings.py"
    }
]

score = 0  # نمره کاربر

for q in questions:
    print("\n" + q["question"])  # نمایش سوال
    for i, option in enumerate(q["options"], start=1):
        print(f"{i}. {option}")  # شماره‌گذاری گزینه‌ها

    while True:
        try:
            choice = int(input("  گزینه صحیح را وارد کنید :  "))
            if 1 <= choice <= len(q["options"]):
                break
            else:
                print("لطفا عددی بین 1 تا 4 انتخاب کنید")
        except ValueError:
            print("لطفاً فقط عدد وارد کنید.")

    selected = q["options"][choice - 1]  # گزینه انتخابی کاربر
    if selected == q["answer"]:
        print("✅ درست است!")
        score += 1
    else:
        print(f"❌ غلط است! جواب درست: {q['answer']}")

print(f"\n🎉 بازی تمام شد! نمره شما: {score}/{len(questions)}")
