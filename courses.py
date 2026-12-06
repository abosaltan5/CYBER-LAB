
from lessons import LESSONS


COURSES = {
    "linux": {
        "title_ar": "أساسيات Linux",
        "title_en": "Linux Fundamentals",
        "description_ar": "تعلم أوامر لينكس وإدارة الملفات والصلاحيات.",
        "description_en": "Learn Linux commands, file management, and permissions.",
    },
    "termux": {
        "title_ar": "مختبر Termux",
        "title_en": "Termux Lab",
        "description_ar": "التعرف على بيئة Termux وأدواتها التعليمية.",
        "description_en": "Explore the Termux environment and its learning tools.",
    },
    "python": {
        "title_ar": "تعلم Python",
        "title_en": "Python Programming",
        "description_ar": "تعلم البرمجة من الصفر والتطبيق العملي.",
        "description_en": "Learn programming from the beginning through practice.",
    },
    "network": {
        "title_ar": "أساسيات الشبكات",
        "title_en": "Network Fundamentals",
        "description_ar": "فهم الشبكات والبروتوكولات وطرق الحماية.",
        "description_en": "Understand networks, protocols, and security principles.",
    },
    "web_security": {
        "title_ar": "أمن تطبيقات الويب",
        "title_en": "Web Security",
        "description_ar": "تعلم مبادئ حماية المواقع واكتشاف الأخطاء بأمان.",
        "description_en": "Learn website protection principles and safe vulnerability awareness.",
    },
    "apk_analysis": {
        "title_ar": "تحليل تطبيقات APK",
        "title_en": "APK Analysis",
        "description_ar": "فحص التطبيقات وفهم أذوناتها ومكوناتها دون تثبيتها.",
        "description_en": "Inspect application permissions and components without installing them.",
    },
    "malware_analysis": {
        "title_ar": "تحليل البرمجيات الخبيثة",
        "title_en": "Malware Analysis",
        "description_ar": "دراسة مؤشرات الملفات المشبوهة وأساليب التحليل الدفاعي.",
        "description_en": "Study suspicious file indicators and defensive analysis methods.",
    },
    "digital_forensics": {
        "title_ar": "التحليل الجنائي الرقمي",
        "title_en": "Digital Forensics",
        "description_ar": "مبادئ جمع الأدلة الرقمية وتحليلها والمحافظة عليها.",
        "description_en": "Learn digital evidence collection, examination, and preservation.",
    },
}


def get_courses(language="ar"):
    result = []

    for key, course in COURSES.items():
        result.append({
            "key": key,
            "title": course["title_ar"] if language == "ar" else course["title_en"],
            "description": course["description_ar"] if language == "ar" else course["description_en"],
            "lessons": LESSONS.get(key, []),
            "lesson_count": len(LESSONS.get(key, [])),
        })

    return result
