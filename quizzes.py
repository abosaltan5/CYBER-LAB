def make_question(question_ar, question_en, options_ar, options_en, answer, explanation_ar, explanation_en):
    return {
        "question_ar": question_ar,
        "question_en": question_en,
        "options_ar": options_ar,
        "options_en": options_en,
        "answer": answer,
        "explanation_ar": explanation_ar,
        "explanation_en": explanation_en,
    }


QUIZZES = {
    "linux": {
        "title_ar": "اختبار أساسيات Linux",
        "title_en": "Linux Basics Quiz",
        "questions": [
            make_question(
                "ما الأمر المستخدم لعرض الملفات والمجلدات؟",
                "Which command lists files and directories?",
                ["ls", "cd", "pwd", "mkdir"],
                ["ls", "cd", "pwd", "mkdir"],
                0,
                "الأمر ls يعرض محتويات المجلد الحالي.",
                "The ls command lists the current directory contents."
            ),
            make_question(
                "ما الأمر الذي يعرض مسار المجلد الحالي؟",
                "Which command shows the current directory path?",
                ["cat", "pwd", "touch", "rm"],
                ["cat", "pwd", "touch", "rm"],
                1,
                "الأمر pwd يعرض مسار العمل الحالي.",
                "The pwd command displays the current working directory."
            ),
            make_question(
                "ما الأمر المستخدم لإنشاء مجلد؟",
                "Which command creates a directory?",
                ["mkdir", "grep", "echo", "whoami"],
                ["mkdir", "grep", "echo", "whoami"],
                0,
                "الأمر mkdir ينشئ مجلدًا جديدًا.",
                "The mkdir command creates a new directory."
            ),
            make_question(
                "ما الأمر المستخدم لقراءة محتوى ملف نصي؟",
                "Which command reads a text file?",
                ["cd", "cat", "clear", "uname"],
                ["cd", "cat", "clear", "uname"],
                1,
                "الأمر cat يعرض محتوى الملفات النصية.",
                "The cat command displays text file contents."
            ),
            make_question(
                "ما وظيفة الأمر chmod؟",
                "What does the chmod command do?",
                ["تغيير الصلاحيات", "حذف المستخدم", "عرض الوقت", "إنشاء شبكة"],
                ["Change permissions", "Delete a user", "Show time", "Create a network"],
                0,
                "يُستخدم chmod لتغيير صلاحيات الملفات والمجلدات.",
                "chmod changes file and directory permissions."
            )
        ]
    },

    "termux": {
        "title_ar": "اختبار مختبر Termux",
        "title_en": "Termux Lab Quiz",
        "questions": [
            make_question(
                "ما هو Termux؟",
                "What is Termux?",
                ["بيئة طرفية لنظام Android", "متصفح صور", "لعبة", "برنامج تصميم"],
                ["A terminal environment for Android", "An image browser", "A game", "A design app"],
                0,
                "Termux يوفر بيئة طرفية لتشغيل أدوات Linux على Android.",
                "Termux provides a terminal environment for Linux tools on Android."
            ),
            make_question(
                "ما الأمر المستخدم لتحديث الحزم؟",
                "Which command updates packages?",
                ["pkg update", "pwd", "ls", "touch"],
                ["pkg update", "pwd", "ls", "touch"],
                0,
                "pkg update يجلب معلومات أحدث الحزم المتاحة.",
                "pkg update refreshes available package information."
            ),
            make_question(
                "ما الأمر المستخدم لتثبيت Python؟",
                "Which command installs Python?",
                ["pkg install python", "python remove", "ls python", "cd python"],
                ["pkg install python", "python remove", "ls python", "cd python"],
                0,
                "يمكن تثبيت Python عبر مدير الحزم pkg.",
                "Python can be installed through the pkg package manager."
            ),
            make_question(
                "أين يوجد مجلد المستخدم الرئيسي غالبًا؟",
                "Where is the user's home directory?",
                ["~", "/system", "/boot", "/dev"],
                ["~", "/system", "/boot", "/dev"],
                0,
                "الرمز ~ يشير إلى مجلد المستخدم الرئيسي.",
                "The ~ symbol refers to the user's home directory."
            ),
            make_question(
                "ما الأمر الذي يعرض إصدار Python؟",
                "Which command displays the Python version?",
                ["python --version", "python --delete", "python --folder", "python --stop"],
                ["python --version", "python --delete", "python --folder", "python --stop"],
                0,
                "الخيار --version يعرض إصدار Python المثبت.",
                "The --version option displays the installed Python version."
            )
        ]
    },    "python": {
        "title_ar": "اختبار أساسيات Python",
        "title_en": "Python Basics Quiz",
        "questions": [
            make_question(
                "ما الكلمة المستخدمة لتعريف دالة في Python؟",
                "Which keyword defines a function in Python?",
                ["func", "def", "function", "make"],
                ["func", "def", "function", "make"],
                1,
                "الكلمة def تُستخدم لتعريف الدوال.",
                "The def keyword is used to define functions."
            ),
            make_question(
                "ما نوع البيانات للقيمة True؟",
                "What is the data type of True?",
                ["String", "Integer", "Boolean", "Float"],
                ["String", "Integer", "Boolean", "Float"],
                2,
                "القيمة True من النوع المنطقي Boolean.",
                "True is a Boolean value."
            ),
            make_question(
                "ما وظيفة print()؟",
                "What does print() do?",
                ["حذف ملف", "عرض البيانات", "إنشاء مجلد", "إيقاف البرنامج"],
                ["Delete a file", "Display data", "Create a directory", "Stop the program"],
                1,
                "تُستخدم print() لعرض النصوص والقيم.",
                "print() displays text and values."
            ),
            make_question(
                "أي رمز يُستخدم لإجراء عملية الضرب؟",
                "Which symbol is used for multiplication?",
                ["+", "*", "/", "-"],
                ["+", "*", "/", "-"],
                1,
                "الرمز * يُستخدم للضرب في Python.",
                "The * symbol performs multiplication in Python."
            ),
            make_question(
                "ما وظيفة القائمة list؟",
                "What is a list used for?",
                ["تخزين مجموعة عناصر", "إيقاف النظام", "تغيير كلمة المرور", "الاتصال بالإنترنت"],
                ["Store a collection of items", "Stop the system", "Change a password", "Connect to the internet"],
                0,
                "القائمة تخزن عدة عناصر بترتيب محدد.",
                "A list stores multiple items in an ordered collection."
            )
        ]
    },

    "network": {
        "title_ar": "اختبار أساسيات الشبكات",
        "title_en": "Networking Basics Quiz",
        "questions": [
            make_question(
                "ما وظيفة عنوان IP؟",
                "What is the purpose of an IP address?",
                ["تمييز جهاز على الشبكة", "زيادة سعة البطارية", "ضغط الصور", "تشغيل الصوت"],
                ["Identify a device on a network", "Increase battery capacity", "Compress images", "Play audio"],
                0,
                "عنوان IP يساعد على تحديد الأجهزة والتواصل بينها عبر الشبكة.",
                "An IP address identifies devices for network communication."
            ),
            make_question(
                "ما وظيفة DNS؟",
                "What does DNS do?",
                ["تحويل أسماء النطاقات إلى عناوين IP", "حذف الملفات", "تشفير الصور", "إدارة البطارية"],
                ["Translate domain names into IP addresses", "Delete files", "Encrypt images", "Manage the battery"],
                0,
                "DNS يساعد في الوصول إلى المواقع باستخدام أسماء النطاقات.",
                "DNS helps resolve domain names to IP addresses."
            ),
            make_question(
                "ماذا يعني HTTPS؟",
                "What does HTTPS indicate?",
                ["اتصال ويب مشفر", "ملف مضغوط", "نظام تشغيل", "لغة برمجة"],
                ["An encrypted web connection", "A compressed file", "An operating system", "A programming language"],
                0,
                "HTTPS يستخدم التشفير لحماية الاتصال بين المتصفح والموقع.",
                "HTTPS encrypts communication between a browser and a website."
            ),
            make_question(
                "ما وظيفة جهاز التوجيه Router؟",
                "What does a router do?",
                ["توجيه البيانات بين الشبكات", "كتابة الأكواد", "تشغيل الفيديو", "تنظيف الملفات"],
                ["Forward data between networks", "Write code", "Play video", "Clean files"],
                0,
                "الموجّه يمرر حزم البيانات بين الشبكات.",
                "A router forwards data packets between networks."
            ),
            make_question(
                "ما المقصود بعرض النطاق Bandwidth؟",
                "What is bandwidth?",
                ["سعة نقل البيانات", "قوة الشاشة", "حجم لوحة المفاتيح", "نوع المعالج"],
                ["Data transfer capacity", "Screen brightness", "Keyboard size", "Processor type"],
                0,
                "عرض النطاق يعبّر عن مقدار البيانات الممكن نقلها خلال مدة معينة.",
                "Bandwidth describes how much data can be transferred over time."
            )
        ]
    },    "web_security": {
        "title_ar": "اختبار أمن تطبيقات الويب",
        "title_en": "Web Application Security Quiz",
        "questions": [
            make_question(
                "ما المقصود بثغرة XSS؟",
                "What is an XSS vulnerability?",
                ["حقن نصوص برمجية في صفحات الويب", "زيادة سرعة الموقع", "ضغط الصور", "تشفير الملفات"],
                ["Injecting scripts into web pages", "Increasing website speed", "Compressing images", "Encrypting files"],
                0,
                "قد تسمح XSS بتنفيذ نصوص غير موثوقة داخل صفحة الويب.",
                "XSS can allow untrusted scripts to run in a web page."
            ),
            make_question(
                "ما الهدف من الحماية من CSRF؟",
                "What is the purpose of CSRF protection?",
                ["منع الطلبات غير المصرح بها باسم المستخدم", "زيادة مساحة التخزين", "تغيير تصميم الموقع", "تسريع الإنترنت"],
                ["Prevent unauthorized requests on behalf of a user", "Increase storage", "Change website design", "Speed up the internet"],
                0,
                "رموز CSRF تساعد على التحقق من أن الطلب صادر من جلسة موثوقة.",
                "CSRF tokens help verify that a request comes from a trusted session."
            ),
            make_question(
                "ما الطريقة الأفضل لتجنب SQL Injection؟",
                "What is the best way to prevent SQL injection?",
                ["استخدام الاستعلامات المعلّمة", "إخفاء اسم قاعدة البيانات فقط", "تعطيل المتصفح", "تغيير لون الصفحة"],
                ["Use parameterized queries", "Only hide the database name", "Disable the browser", "Change the page color"],
                0,
                "الاستعلامات المعلّمة تفصل البيانات عن أوامر SQL.",
                "Parameterized queries separate data from SQL commands."
            ),
            make_question(
                "لماذا نتحقق من مدخلات المستخدم؟",
                "Why should user input be validated?",
                ["لتقليل البيانات غير الصحيحة والخطرة", "لتغيير لغة الجهاز", "لزيادة حجم الصور", "لإيقاف الخادم"],
                ["To reduce invalid and unsafe data", "To change device language", "To enlarge images", "To stop the server"],
                0,
                "التحقق من المدخلات يساعد على منع البيانات غير المتوقعة.",
                "Input validation helps prevent unexpected data."
            ),
            make_question(
                "ما فائدة خاصية HttpOnly في ملفات Cookies؟",
                "What is the benefit of the HttpOnly cookie flag?",
                ["تقليل وصول JavaScript إلى ملف الارتباط", "زيادة سرعة المعالج", "حذف سجل المتصفح", "تغيير عنوان IP"],
                ["Limit JavaScript access to the cookie", "Increase CPU speed", "Delete browser history", "Change the IP address"],
                0,
                "خاصية HttpOnly تمنع JavaScript من قراءة ملف الارتباط مباشرة.",
                "HttpOnly prevents JavaScript from directly reading the cookie."
            )
        ]
    },

    "apk_analysis": {
        "title_ar": "اختبار تحليل تطبيقات APK",
        "title_en": "APK Analysis Quiz",
        "questions": [
            make_question(
                "ما هو ملف APK؟",
                "What is an APK file?",
                ["حزمة تثبيت تطبيق Android", "ملف صوتي", "صورة", "قاعدة بيانات فقط"],
                ["An Android application package", "An audio file", "An image", "Only a database"],
                0,
                "APK هو تنسيق حزمة تطبيقات Android.",
                "APK is the package format for Android applications."
            ),
            make_question(
                "ما فائدة بصمة SHA-256؟",
                "What is the purpose of a SHA-256 hash?",
                ["التحقق من سلامة الملف ومقارنته", "تشغيل التطبيق", "تغيير اسم الملف", "زيادة حجمه"],
                ["Verify and compare file integrity", "Run the app", "Rename the file", "Increase its size"],
                0,
                "تساعد البصمة في معرفة ما إذا كان محتوى الملف قد تغيّر.",
                "A hash helps determine whether file contents have changed."
            ),
            make_question(
                "ماذا تفعل عند استلام APK مجهول؟",
                "What should you do with an unknown APK?",
                ["فحصه دون تثبيته", "تثبيته فورًا", "منحه كل الصلاحيات", "إرساله للجميع"],
                ["Inspect it without installing it", "Install it immediately", "Grant all permissions", "Send it to everyone"],
                0,
                "الأفضل فحص الملف ومصدره قبل التفكير في استخدامه.",
                "Inspect the file and its source before considering its use."
            ),
            make_question(
                "أين تُعرّف صلاحيات تطبيق Android؟",
                "Where are Android app permissions declared?",
                ["AndroidManifest.xml", "README.txt", "style.css", "index.html"],
                ["AndroidManifest.xml", "README.txt", "style.css", "index.html"],
                0,
                "يحتوي AndroidManifest.xml على تعريفات مهمة منها الصلاحيات.",
                "AndroidManifest.xml contains important declarations including permissions."
            ),
            make_question(
                "ماذا يعني طلب التطبيق صلاحية غير متناسبة مع وظيفته؟",
                "What might an unrelated app permission indicate?",
                ["يستحق الفحص والحذر", "أنه آمن بالتأكيد", "أنه أسرع", "أنه لا يحتاج مراجعة"],
                ["It deserves inspection and caution", "It is definitely safe", "It is faster", "It needs no review"],
                0,
                "الصلاحيات غير المتناسبة قد تكون مؤشرًا يستدعي التحقق.",
                "Unusual permissions can be a signal that deserves investigation."
            )
        ]
    },    "malware_analysis": {
        "title_ar": "اختبار تحليل البرمجيات الخبيثة",
        "title_en": "Malware Analysis Quiz",
        "questions": [
            make_question(
                "ما المقصود بالبرمجيات الخبيثة؟",
                "What is malware?",
                ["برامج مصممة لإحداث ضرر أو نشاط غير مصرح به", "برامج تحرير النصوص", "برامج رسم فقط", "أدوات نسخ احتياطي"],
                ["Software designed to cause harm or perform unauthorized activity", "Text editors", "Drawing software", "Backup tools"],
                0,
                "البرمجيات الخبيثة قد تضر الأجهزة أو البيانات أو الخصوصية.",
                "Malware can harm devices, data, or privacy."
            ),
            make_question(
                "ما أول خطوة آمنة عند الاشتباه بملف خبيث؟",
                "What is a safe first step when a file is suspicious?",
                ["عدم تشغيله وعزله للفحص", "فتحه مباشرة", "منحه صلاحيات المدير", "إرساله للآخرين"],
                ["Do not run it; isolate it for inspection", "Open it immediately", "Grant administrator privileges", "Send it to others"],
                0,
                "عدم تشغيل الملف يقلل احتمال حدوث ضرر.",
                "Avoiding execution reduces the chance of harm."
            ),
            make_question(
                "ما فائدة التحليل الثابت؟",
                "What is the purpose of static analysis?",
                ["فحص الملف دون تشغيله", "تشغيل الملف على الجهاز الأساسي", "حذف نظام التشغيل", "تغيير امتداد الملف"],
                ["Inspect a file without executing it", "Run it on the main device", "Delete the operating system", "Change its extension"],
                0,
                "التحليل الثابت يدرس خصائص الملف دون تشغيله.",
                "Static analysis examines file properties without executing it."
            ),
            make_question(
                "ما وظيفة برنامج مكافحة الفيروسات؟",
                "What is the purpose of antivirus software?",
                ["اكتشاف التهديدات والمساعدة في التعامل معها", "زيادة حجم الملفات", "إنشاء مواقع", "تغيير لغة النظام"],
                ["Detect threats and help handle them", "Increase file sizes", "Create websites", "Change system language"],
                0,
                "تساعد برامج الحماية على اكتشاف الملفات والأنشطة المشبوهة.",
                "Security software helps detect suspicious files and activity."
            ),
            make_question(
                "لماذا نستخدم بيئة اختبار معزولة؟",
                "Why use an isolated testing environment?",
                ["تقليل تأثير الملفات الخطرة على النظام الأساسي", "زيادة سرعة الإنترنت", "توفير مساحة الشاشة", "تغيير كلمة المرور"],
                ["Reduce the impact of dangerous files on the main system", "Increase internet speed", "Save screen space", "Change a password"],
                0,
                "العزل يقلل المخاطر على الأجهزة والبيانات الأساسية.",
                "Isolation reduces risks to primary devices and data."
            )
        ]
    },

    "digital_forensics": {
        "title_ar": "اختبار التحليل الجنائي الرقمي",
        "title_en": "Digital Forensics Quiz",
        "questions": [
            make_question(
                "ما الهدف من التحليل الجنائي الرقمي؟",
                "What is the goal of digital forensics?",
                ["جمع الأدلة الرقمية وفحصها بطريقة موثوقة", "تعديل الأدلة", "حذف الملفات", "زيادة سرعة الجهاز"],
                ["Collect and examine digital evidence reliably", "Modify evidence", "Delete files", "Increase device speed"],
                0,
                "يساعد التحليل الجنائي الرقمي على فهم الأدلة مع الحفاظ على سلامتها.",
                "Digital forensics examines evidence while preserving its integrity."
            ),
            make_question(
                "لماذا نحسب بصمة رقمية للملف؟",
                "Why calculate a file hash?",
                ["للتحقق من سلامة الملف", "لتغيير محتواه", "لتشغيله", "لإخفاء اسمه"],
                ["To verify file integrity", "To change its contents", "To execute it", "To hide its name"],
                0,
                "تُستخدم البصمة لمقارنة الملف والتحقق من عدم تغيّره.",
                "A hash helps compare a file and verify that it has not changed."
            ),
            make_question(
                "ما المقصود بسلسلة حيازة الأدلة؟",
                "What is chain of custody?",
                ["توثيق من تعامل مع الدليل ومتى", "تغيير اسم الدليل", "ضغط الملفات", "نسخ البرامج"],
                ["Documenting who handled evidence and when", "Renaming evidence", "Compressing files", "Copying programs"],
                0,
                "توثيق التعامل مع الأدلة يساعد على إثبات موثوقيتها.",
                "Handling records help establish evidence reliability."
            ),
            make_question(
                "على ماذا يُفضّل إجراء الفحص؟",
                "What should forensic examination preferably use?",
                ["نسخة عمل من الدليل", "الأصل مباشرة دون توثيق", "ملف مجهول", "جهاز شخص آخر"],
                ["A working copy of the evidence", "The original without documentation", "An unknown file", "Someone else's device"],
                0,
                "استخدام نسخة عمل يساعد في الحفاظ على الدليل الأصلي.",
                "A working copy helps preserve the original evidence."
            ),
            make_question(
                "لماذا نوثّق التوقيت والمنطقة الزمنية؟",
                "Why document timestamps and time zones?",
                ["لفهم تسلسل الأحداث بدقة", "لتغيير وقت الجهاز", "لتسريع التحليل", "لإخفاء النشاط"],
                ["To understand the event timeline accurately", "To change device time", "To speed up analysis", "To hide activity"],
                0,
                "توثيق التوقيت يساعد على ترتيب الأحداث ومقارنتها.",
                "Timestamp documentation helps order and compare events."
            )
        ]
    }
}
