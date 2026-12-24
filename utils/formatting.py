"""تنسيق رسائل البوت (قوائم الترحيب والمساعدة)."""




# ============================================================
# من الملف الأصلي: formatting.py
# ============================================================


# حد الرسالة النصية الواحدة في واتساب وتيليجرام (4096)
TEXT_MESSAGE_LIMIT = 4096


def chunk_text(text, limit=TEXT_MESSAGE_LIMIT):
    """
    يقسّم النص الطويل إلى مقاطع لا تتجاوز حد منصة الرسائل.

    بدون تقسيم كانت الرسائل تُقصّ عند منتصف الجملة فتصل "نص" ناقص،
    أو يُرفض الإرسال كلياً في تيليجرام. المقطع يُفضَّل أن ينتهي عند
    نهاية سطر حتى تبقى القراءة مريحة.
    """
    text = str(text)
    if len(text) <= limit:
        return [text] if text else []

    chunks = []
    rest = text
    while rest:
        if len(rest) <= limit:
            chunks.append(rest)
            break
        window = rest[:limit]
        cut = window.rfind("\n")
        if cut < limit // 4:
            space = window.rfind(" ")
            if space >= limit // 4:
                cut = space
        if cut <= 0:
            # لا يوجد موضع كسر مناسب — اقطع عند الحد تماماً
            chunks.append(rest[:limit])
            rest = rest[limit:]
            continue
        # نضم علامة الكسر إلى المقطع الحالي حتى لا نفقد أي حرف
        # (cut <= limit-1 دائماً، فالطول الناتج لا يتجاوز limit)
        chunks.append(rest[:cut + 1])
        rest = rest[cut + 1:]
    return chunks


def header(text):
    return f"━━━━━━━━━━━━━━━━━━━━\n{text}\n━━━━━━━━━━━━━━━━━━━━"

def bold(text):
    return f"**{text}**"

def success(text):
    return f"✅ {text}"

def error(text):
    return f"❌ {text}"

def info(text):
    return f"ℹ️ {text}"

def numbered(num, text):
    return f"{num}. {text}"

def menu_item(emoji, title, description=""):
    if description:
        return f"{emoji} {title}\n   {description}"
    return f"{emoji} {title}"

def help_message():
    # نص لقطات التنفيذ (نفس ما كان يعمل يوم تصوير الصور) — يُستخدم في /start و /help
    return (
        "🎓 بوت الخدمات الجامعية\n\n"
        "أهلاً بك! أنا مساعدك الأكاديمي، أرسل سؤالك أو ملفك وسأجيبك فوراً.\n\n"
        "الخدمات المتاحة:\n"
        "• 💬 إجابة الاستفسارات الأكاديمية العامة.\n"
        "• 📄 تلخيص وترجمة الملفات (PDF / Word / صور).\n"
        "• 🎙️ تحويل المقاطع الصوتية إلى نص والإجابة عليها.\n"
        "• 📚 عرض الشيتات والمقررات (أرسل /login للتسجيل).\n\n"
        "⚙️ أدمن المحتوى؟ أرسل /admin للوحة التحكم."
    )

def student_welcome_menu():
    return f"""
{header("👋 أهلاً بك!")}

اختر ما تريد:
━━━━━━━━━━━━━━━━━━━━
{numbered(1, "❓ سؤال عن الجامعة")}
{numbered(2, "📚 سؤال عن مادة")}
{numbered(3, "📖 موادي")}
━━━━━━━━━━━━━━━━━━━━
"""

def instructor_welcome_menu():
    return f"""
{header("👋 أهلاً أستاذي!")}

اختر ما تريد:
━━━━━━━━━━━━━━━━━━━━
{numbered(1, "📚 عرض المواد")}
{numbered(2, "➕ إضافة مادة")}
{numbered(3, "🗑️ حذف مادة")}
━━━━━━━━━━━━━━━━━━━━
"""

def my_courses_list(courses):
    if not courses:
        return header("📚 موادي") + "\n\n" + info("لا توجد مواد مسجلة لك")
    lines = [header("📚 موادي"), ""]
    for i, course in enumerate(courses, 1):
        lines.append(numbered(i, course.get("name", "مادة")))
    return "\n".join(lines)

def add_content_prompt():
    return f"""
{header("➕ إضافة محتوى")}

اختر نوع المادة:
━━━━━━━━━━━━━━━━━━━━
{numbered(1, "مادة موجودة")}
{numbered(2, "مادة جديدة")}
━━━━━━━━━━━━━━━━━━━━
"""

def guest_menu():
    return f"""
{header("👤 مرحباً بك كزائر!")}

يمكنك الآن:
━━━━━━━━━━━━━━━━━━━━
💬 طرح أسئلة عن الجامعة
📄 إرسال ملف لتلخيصه أو ترجمته
🎙️ إرسال رسالة صوتية
━━━━━━━━━━━━━━━━━━━━

للوصول للمقررات والشيتات سجّل الدخول
"""
