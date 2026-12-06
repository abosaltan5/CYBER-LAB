TRANSLATIONS = {
    "ar": {
        "home": "الرئيسية",
        "academy": "الأكاديمية",
        "courses": "الدورات التعليمية",
        "lessons": "الدروس",
        "quizzes": "الاختبارات",
        "labs": "المختبرات",
        "tools": "الأدوات",
        "profile": "الملف الشخصي",
        "certificates": "الشهادات",
        "login": "تسجيل الدخول",
        "register": "إنشاء حساب",
        "logout": "تسجيل الخروج",
        "dashboard": "لوحة التحكم",
        "progress": "التقدم",
        "level": "المستوى",
        "experience": "نقاط الخبرة",
        "completed": "مكتمل",
        "start": "ابدأ الآن",
        "continue": "متابعة",
        "language": "اللغة",
        "welcome": "مرحبًا بك في أكاديمية سايبر لاب"
    },

    "en": {
        "home": "Home",
        "academy": "Academy",
        "courses": "Courses",
        "lessons": "Lessons",
        "quizzes": "Quizzes",
        "labs": "Labs",
        "tools": "Tools",
        "profile": "Profile",
        "certificates": "Certificates",
        "login": "Login",
        "register": "Create Account",
        "logout": "Logout",
        "dashboard": "Dashboard",
        "progress": "Progress",
        "level": "Level",
        "experience": "Experience Points",
        "completed": "Completed",
        "start": "Start Now",
        "continue": "Continue",
        "language": "Language",
        "welcome": "Welcome to CYBER LAB ACADEMY"
    }
}


def get_translation(language="ar"):
    return TRANSLATIONS.get(language, TRANSLATIONS["ar"])
