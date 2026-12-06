LESSONS = {
    "linux": [
        {
            "id": "linux_01",
            "title_ar": "مقدمة إلى Linux",
            "title_en": "Introduction to Linux",
            "description_ar": "تعرّف على نظام Linux واستخداماته.",
            "description_en": "Learn about Linux and its uses.",
            "content_ar": "Linux نظام تشغيل مفتوح المصدر. يُستخدم في الخوادم وأجهزة الحاسوب والأنظمة المدمجة.",
            "content_en": "Linux is an open-source operating system used on servers, computers, and embedded systems.",
            "steps_ar": [
                "Linux نظام تشغيل مفتوح المصدر، ويُستخدم في الخوادم والحواسيب والهواتف والأنظمة المدمجة.",
                "تتعامل مع Linux عبر الطرفية (Terminal)، حيث تكتب أوامر نصية لتنفيذ المهام.",
                "كل أمر له وظيفة محددة؛ اقرأ الأمر وافهمه قبل تنفيذه."
            ],
            "steps_en": [
                "Linux is an open-source operating system used on servers, computers, phones, and embedded systems.",
                "You can interact with Linux through a terminal by entering text commands.",
                "Each command has a specific purpose; understand a command before running it."
            ],
            "commands": [
                {
                    "label_ar": "عرض المسار الحالي",
                    "label_en": "Show the current directory",
                    "code": "pwd",
                    "output_ar": "يعرض مسار المجلد الذي تعمل بداخله حاليًا.",
                    "output_en": "Displays the directory you are currently working in."
                },
                {
                    "label_ar": "عرض الملفات والمجلدات",
                    "label_en": "List files and directories",
                    "code": "ls",
                    "output_ar": "يعرض محتويات المجلد الحالي.",
                    "output_en": "Lists the contents of the current directory."
                },
                {
                    "label_ar": "معرفة إصدار النظام",
                    "label_en": "Check system information",
                    "code": "uname -a",
                    "output_ar": "يعرض معلومات عامة عن نواة النظام والجهاز.",
                    "output_en": "Displays general information about the system kernel and device."
                }
            ],
            "exercise_ar": "افتح Termux ونفّذ الأوامر الثلاثة بالترتيب. لاحظ الفرق بين المسار الحالي ومحتويات المجلد ومعلومات النظام.",
            "exercise_en": "Open Termux and run the three commands in order. Observe the difference between the current path, directory contents, and system information.",
            "expected_output_ar": "ستحصل على مسار مجلدك، ثم قائمة الملفات والمجلدات، ثم معلومات النظام. تختلف النتائج حسب جهازك.",
            "expected_output_en": "You will see your directory path, then a list of files and folders, then system information. Results vary by device.",
            "level": "beginner"
        },
        {
            "id": "linux_02",
            "title_ar": "التعامل مع الملفات",
            "title_en": "Working with Files",
            "description_ar": "تعلّم أساسيات عرض الملفات والمجلدات.",
            "description_en": "Learn basic file and directory navigation.",
            "content_ar": "أوامر تعليمية: pwd لعرض المسار الحالي، ls لعرض الملفات، وmkdir لإنشاء مجلد.",
            "content_en": "Learning commands: pwd shows the current path, ls lists files, and mkdir creates a directory.",
            "level": "beginner"
        }
    ],

    "termux": [
        {
            "id": "termux_01",
            "title_ar": "مقدمة إلى Termux",
            "title_en": "Introduction to Termux",
            "description_ar": "تعرّف على بيئة الطرفية في Android.",
            "description_en": "Explore the terminal environment on Android.",
            "content_ar": "Termux تطبيق يوفر بيئة سطر أوامر على Android لأغراض التعلم والبرمجة.",
            "content_en": "Termux provides a command-line environment on Android for learning and programming.",
            "level": "beginner"
        }
    ],

    "python": [
        {
            "id": "python_01",
            "title_ar": "مقدمة إلى Python",
            "title_en": "Introduction to Python",
            "description_ar": "تعرّف على لغة Python وأول برنامج.",
            "description_en": "Learn about Python and your first program.",
            "content_ar": "Python لغة برمجة سهلة القراءة. جرّب: print('Hello World') لعرض رسالة.",
            "content_en": "Python is a readable programming language. Try: print('Hello World') to display a message.",
            "level": "beginner"
        },
        {
            "id": "python_02",
            "title_ar": "المتغيرات",
            "title_en": "Variables",
            "description_ar": "تعلّم تخزين البيانات في المتغيرات.",
            "description_en": "Learn how to store data in variables.",
            "content_ar": "مثال: name = 'Ali' ثم print(name). المتغير يخزن قيمة يمكن استخدامها لاحقاً.",
            "content_en": "Example: name = 'Ali' then print(name). A variable stores a value for later use.",
            "level": "beginner"
        }
    ],

    "network": [
        {
            "id": "network_01",
            "title_ar": "أساسيات الشبكات",
            "title_en": "Networking Basics",
            "description_ar": "تعرّف على مفهوم الشبكات وعناوين IP.",
            "description_en": "Understand networks and IP addresses.",
            "content_ar": "الشبكة تربط الأجهزة لتبادل البيانات. عنوان IP يساعد على تمييز الجهاز داخل الشبكة.",
            "content_en": "A network connects devices to exchange data. An IP address helps identify a device on a network.",
            "level": "beginner"
        }
    ],

    "web_security": [
        {
            "id": "web_01",
            "title_ar": "مقدمة إلى أمن الويب",
            "title_en": "Introduction to Web Security",
            "description_ar": "تعلّم مبادئ حماية المواقع.",
            "description_en": "Learn the principles of website protection.",
            "content_ar": "أمن الويب يهتم بحماية المواقع والبيانات والجلسات من الأخطاء والثغرات.",
            "content_en": "Web security focuses on protecting websites, data, and sessions from vulnerabilities.",
            "level": "beginner"
        }
    ],

    "apk_analysis": [
        {
            "id": "apk_01",
            "title_ar": "التعرّف على ملفات APK",
            "title_en": "Understanding APK Files",
            "description_ar": "تعرّف على بنية تطبيقات Android.",
            "description_en": "Understand the structure of Android applications.",
            "content_ar": "ملف APK هو حزمة تثبيت تطبيق Android. يمكن دراسة معلوماته وبياناته دون تثبيته.",
            "content_en": "An APK is an Android application package. Its metadata can be studied without installing it.",
            "level": "beginner"
        }
    ],

    "malware_analysis": [
        {
            "id": "malware_01",
            "title_ar": "مبادئ تحليل البرمجيات الضارة",
            "title_en": "Malware Analysis Principles",
            "description_ar": "تعلّم أساليب الفحص الدفاعي الآمن.",
            "description_en": "Learn safe defensive inspection methods.",
            "content_ar": "يركز التحليل الدفاعي على فهم الملفات المشبوهة باستخدام بيئات معزولة وأدوات فحص موثوقة، دون تشغيلها.",
            "content_en": "Defensive analysis examines suspicious files using isolated environments and trusted inspection tools without executing them.",
            "level": "beginner"
        }
    ],

    "digital_forensics": [
        {
            "id": "forensics_01",
            "title_ar": "مقدمة إلى الأدلة الرقمية",
            "title_en": "Introduction to Digital Forensics",
            "description_ar": "تعرّف على جمع الأدلة الرقمية وحفظها.",
            "description_en": "Learn how digital evidence is collected and preserved.",
            "content_ar": "الأدلة الرقمية هي بيانات يمكن فحصها ضمن إجراءات تحافظ على سلامتها وخصوصيتها.",
            "content_en": "Digital evidence is data examined through procedures that preserve its integrity and privacy.",
            "level": "beginner"
        }
    ]
}


def get_lessons(course_key):
    return LESSONS.get(course_key, [])


def get_lesson(course_key, lesson_id):
    for lesson in get_lessons(course_key):
        if lesson["id"] == lesson_id:
            return lesson

    return None


def get_all_lessons():
    result = []

    for course_key, lessons in LESSONS.items():
        for lesson in lessons:
            item = dict(lesson)
            item["course_key"] = course_key
            result.append(item)

    return result
