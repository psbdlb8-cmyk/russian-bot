"""
🤖 بوت تعلم اللغة الروسية للمصريين
Russian Language Learning Bot for Egyptians
Бот для обучения русскому языку для египтян

УСТАНОВКА / التثبيت:
    pip install python-telegram-bot==20.7

ЗАПУСК / التشغيل:
    1. Получите токен у @BotFather в Telegram
    2. Вставьте токен в переменную BOT_TOKEN ниже
    3. python russian_bot.py
"""

import logging
import random
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ConversationHandler,
    filters,
    ContextTypes,
)

# ══════════════════════════════════════════════
#  🔑  7357955171:AAHHUG756MLiU24G0_fNoZdRjlTBXT23DrQ
# ══════════════════════════════════════════════
BOT_TOKEN = "7357955171:AAHHUG756MLiU24G0_fNoZdRjlTBXT23DrQ"   # ← замените на токен от @BotFather

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ══════════════════════════════════════════════
#  СОСТОЯНИЯ ДИАЛОГА
# ══════════════════════════════════════════════
MAIN_MENU, LESSON, QUIZ, WAITING_ANSWER, PRACTICE_CHAT = range(5)

# ══════════════════════════════════════════════
#  📚 УЧЕБНЫЙ МАТЕРИАЛ
# ══════════════════════════════════════════════

ALPHABET = [
    ("А а", "آ – كـ (أنا) ana"),
    ("Б б", "بـ – كـ (باب) bab"),
    ("В в", "فـ – كـ (فودكا) vodka"),
    ("Г г", "جـ – كـ (مدينة) gorod"),
    ("Д д", "دـ – كـ (منزل) dom"),
    ("Е е", "يي – كـ (يأكل) yest"),
    ("Ж ж", "جـ مجوهرات – zhenshchina"),
    ("З з", "زـ – كـ (قلعة) zamok"),
    ("И и", "إي – كـ (اسم) imya"),
    ("Й й", "ي قصيرة – krai"),
    ("К к", "كـ – كـ (قطة) koshka"),
    ("Л л", "لـ – كـ (قمر) luna"),
    ("М м", "مـ – كـ (أم) mama"),
    ("Н н", "نـ – كـ (ليل) noch"),
    ("О о", "أو – كـ (نافذة) okno"),
    ("П п", "بـ – كـ (أب) papa"),
    ("Р р", "رـ مرجرج – krasnyy"),
    ("С с", "سـ – كـ (قلب) serdtse"),
    ("Т т", "تـ – كـ (هنا) tut"),
    ("У у", "أو – كـ (صباح) utro"),
    ("Ф ф", "فـ – كـ (فاكهة) frukt"),
    ("Х х", "خـ – كـ (خبز) khleb"),
    ("Ц ц", "تسـ – tsvet"),
    ("Ч ч", "تشـ – كـ (ساعة) chas"),
    ("Ш ш", "شـ – كـ (شوكولاتة) shokolad"),
    ("Щ щ", "شش – shchi"),
    ("Ъ ъ", "علامة صلبة – لا صوت"),
    ("Ы ы", "إي غليظة – ty"),
    ("Ь ь", "علامة لينة – تليين"),
    ("Э э", "إي مفتوحة – eto"),
    ("Ю ю", "يو – كـ (يونيو) yug"),
    ("Я я", "يا – كـ (أنا) ya"),
]

LESSONS = {
    "greetings": {
        "title": "🙋 التحيات / Приветствия",
        "content": [
            ("Привет!", "مرحباً / Hi!", "pri-VYET"),
            ("Здравствуйте!", "مرحباً رسمي / Hello formal", "ZDRAV-stvuy-tye"),
            ("Доброе утро!", "صباح الخير / Good morning", "DOB-ro-ye OOT-ro"),
            ("Добрый день!", "مساء الخير / Good afternoon", "DOB-ryy dyen"),
            ("Добрый вечер!", "مساء النور / Good evening", "DOB-ryy VYE-chir"),
            ("Спокойной ночи!", "تصبح على خير / Good night", "spa-KOY-noy NO-chi"),
            ("До свидания!", "مع السلامة / Goodbye", "da svi-DA-ni-ya"),
            ("Пока!", "باي / Bye", "pa-KA"),
        ],
    },
    "numbers": {
        "title": "🔢 الأرقام / Числа",
        "content": [
            ("Один / 1", "واحد", "a-DIN"),
            ("Два / 2", "اثنان", "dva"),
            ("Три / 3", "ثلاثة", "tri"),
            ("Четыре / 4", "أربعة", "chi-TY-rye"),
            ("Пять / 5", "خمسة", "pyat"),
            ("Шесть / 6", "ستة", "shest"),
            ("Семь / 7", "سبعة", "syem"),
            ("Восемь / 8", "ثمانية", "VO-syem"),
            ("Девять / 9", "تسعة", "DYE-vyat"),
            ("Десять / 10", "عشرة", "DYE-syat"),
            ("Двадцать / 20", "عشرون", "DVA-tsat"),
            ("Сто / 100", "مئة", "sto"),
            ("Тысяча / 1000", "ألف", "TY-sya-cha"),
        ],
    },
    "family": {
        "title": "👨‍👩‍👧 العائلة / Семья",
        "content": [
            ("Мама", "أمّ / Mother", "MA-ma"),
            ("Папа", "أبّ / Father", "PA-pa"),
            ("Сын", "ابن / Son", "syn"),
            ("Дочь", "ابنة / Daughter", "doch"),
            ("Брат", "أخ / Brother", "brat"),
            ("Сестра", "أخت / Sister", "sys-TRA"),
            ("Дедушка", "جدّ / Grandfather", "DYE-doosh-ka"),
            ("Бабушка", "جدّة / Grandmother", "BA-boosh-ka"),
            ("Муж", "زوج / Husband", "moozh"),
            ("Жена", "زوجة / Wife", "zhi-NA"),
            ("Дети", "أطفال / Children", "DYE-ti"),
        ],
    },
    "food": {
        "title": "🍽️ الطعام / Еда",
        "content": [
            ("Хлеб", "خبز / Bread", "khleb"),
            ("Вода", "ماء / Water", "va-DA"),
            ("Молоко", "حليب / Milk", "ma-la-KO"),
            ("Рис", "أرز / Rice", "ris"),
            ("Мясо", "لحم / Meat", "MYA-sa"),
            ("Курица", "دجاج / Chicken", "KOO-ri-tsa"),
            ("Рыба", "سمك / Fish", "RY-ba"),
            ("Яйцо", "بيضة / Egg", "yay-TSO"),
            ("Чай", "شاي / Tea", "chay"),
            ("Кофе", "قهوة / Coffee", "KO-fye"),
            ("Сахар", "سكّر / Sugar", "SA-khar"),
            ("Соль", "ملح / Salt", "sol"),
            ("Суп", "حساء / Soup", "soop"),
        ],
    },
    "phrases": {
        "title": "💬 عبارات مفيدة / Полезные фразы",
        "content": [
            ("Как тебя зовут?", "ما اسمك؟", "kak tye-BYA za-VOOT"),
            ("Меня зовут...", "اسمي...", "mye-NYA za-VOOT"),
            ("Как дела?", "كيف حالك؟", "kak dye-LA"),
            ("Хорошо, спасибо!", "بخير، شكراً", "kha-ra-SHO spa-SI-ba"),
            ("Пожалуйста", "من فضلك / عفواً", "pa-ZHA-luy-sta"),
            ("Спасибо", "شكراً", "spa-SI-ba"),
            ("Извините", "عفواً / آسف", "iz-vi-NI-tye"),
            ("Я не понимаю", "لا أفهم", "ya nye pa-ni-MA-yu"),
            ("Где находится...?", "أين يوجد...؟", "gdye na-KHO-dit-sya"),
            ("Сколько стоит?", "بكم؟", "SKOL-ka STO-it"),
            ("Я люблю тебя", "أحبك", "ya lyub-LYU tye-BYA"),
        ],
    },
    "colors": {
        "title": "🎨 الألوان / Цвета",
        "content": [
            ("Красный", "أحمر / Red", "KRAS-nyy"),
            ("Синий", "أزرق / Blue", "SI-niy"),
            ("Зелёный", "أخضر / Green", "zye-LYO-nyy"),
            ("Жёлтый", "أصفر / Yellow", "ZHOL-tyy"),
            ("Белый", "أبيض / White", "BYE-lyy"),
            ("Чёрный", "أسود / Black", "CHOR-nyy"),
            ("Оранжевый", "برتقالي / Orange", "a-RAN-zhe-vyy"),
            ("Розовый", "وردي / Pink", "RO-za-vyy"),
            ("Фиолетовый", "بنفسجي / Purple", "fi-a-LYE-ta-vyy"),
            ("Коричневый", "بني / Brown", "ka-RICH-nye-vyy"),
            ("Серый", "رمادي / Grey", "SYE-ryy"),
        ],
    },
}

QUIZ_QUESTIONS = [
    {"q": "كيف تترجم 'شكراً' بالروسية؟", "options": ["Привет", "Спасибо", "Пожалуйста", "Извините"], "answer": "Спасибо"},
    {"q": "كيف تقول 'ماء' بالروسية؟", "options": ["Молоко", "Хлеб", "Вода", "Сок"], "answer": "Вода"},
    {"q": "ماذا يعني 'Добрый день'؟", "options": ["صباح الخير", "مساء الخير", "مرحباً", "مع السلامة"], "answer": "مساء الخير"},
    {"q": "كيف تقول 'أمّ' بالروسية؟", "options": ["Папа", "Мама", "Бабушка", "Сестра"], "answer": "Мама"},
    {"q": "ما معنى 'Пять'؟", "options": ["ثلاثة", "سبعة", "خمسة", "تسعة"], "answer": "خمسة"},
    {"q": "كيف تقول 'أحمر' بالروسية؟", "options": ["Синий", "Зелёный", "Красный", "Белый"], "answer": "Красный"},
    {"q": "ماذا يعني 'Как тебя зовут?'", "options": ["كيف حالك؟", "ما اسمك؟", "أين تسكن؟", "كم عمرك؟"], "answer": "ما اسمك؟"},
    {"q": "ما معنى 'Брат'؟", "options": ["زوج", "أب", "أخ", "ابن"], "answer": "أخ"},
    {"q": "كيف تقول 'دجاج' بالروسية؟", "options": ["Рыба", "Мясо", "Суп", "Курица"], "answer": "Курица"},
    {"q": "ماذا يعني 'Я не понимаю'؟", "options": ["لا أتكلم", "لا أفهم", "لا أعرف", "لا أريد"], "answer": "لا أفهم"},
    {"q": "كم يساوي 'Десять'؟", "options": ["٥", "٧", "١٠", "٢٠"], "answer": "١٠"},
    {"q": "كيف تقول 'أبيض' بالروسية؟", "options": ["Чёрный", "Серый", "Белый", "Розовый"], "answer": "Белый"},
]

CHAT_SCENARIOS = [
    {
        "scenario": "في المطعم 🍽️ / В ресторане",
        "bot_starts": "Добрый день! Что вы хотите заказать?\n(مساء الخير! ماذا تريد أن تطلب؟)",
        "hints": ["قل 'Я хочу...' = أريد...", "استخدم كلمات من درس الطعام"],
        "follow_ups": {
            "хочу": "Отличный выбор! Что ещё? ✨\n(اختيار ممتاز! ماذا أيضاً؟)",
            "рыб": "Рыба сегодня очень свежая! 🐟\n(السمك طازج اليوم!)",
            "курица": "Курица с рисом — это вкусно! 🍗\n(الدجاج مع الأرز لذيذ!)",
            "хлеб": "Хлеб бесплатно! 🍞\n(الخبز مجاني!)",
            "вод": "Вода — хороший выбор! 💧\n(الماء اختيار جيد!)",
            "суп": "Суп сегодня очень вкусный! 🍲\n(الحساء لذيذ اليوم!)",
            "спасибо": "Пожалуйста! Приятного аппетита! 😊\n(عفواً! بالهناء والشفاء!)",
        },
    },
    {
        "scenario": "التعارف 👋 / Знакомство",
        "bot_starts": "Привет! Меня зовут Иван. Как тебя зовут?\n(مرحباً! اسمي إيفان. ما اسمك؟)",
        "hints": ["رد بـ 'Меня зовут [اسمك]' = اسمي [اسمك]"],
        "follow_ups": {
            "зовут": "Очень приятно! 😊 Ты из Египта?\n(تشرفت! أنت من مصر؟)",
            "привет": "Привет! Как дела? 😄\n(مرحباً! كيف حالك؟)",
            "египт": "Египет — красивая страна! Пирамиды! 🏛️\n(مصر بلد جميل! الأهرامات!)",
            "хорош": "Замечательно! Я тоже! 🌟\n(رائع! أنا أيضاً!)",
            "привет": "Привет-привет! Как тебя зовут?\n(أهلاً! ما اسمك؟)",
        },
    },
    {
        "scenario": "في المتجر 🛒 / В магазине",
        "bot_starts": "Добрый день! Чем могу помочь?\n(مساء الخير! كيف يمكنني مساعدتك؟)",
        "hints": ["اسأل 'Сколько стоит...?' = بكم...؟"],
        "follow_ups": {
            "стоит": "Это стоит 500 рублей. 💰\n(هذا يكلف ٥٠٠ روبل)",
            "спасибо": "Пожалуйста! Приходите ещё! 🙂\n(عفواً! تفضل مرة أخرى!)",
            "хочу": "Хорошо, сейчас принесу. ✅\n(حسناً، سأحضره الآن)",
            "дорого": "Могу сделать скидку! 😊\n(يمكنني عمل خصم!)",
            "дёшево": "Да, у нас хорошие цены! 👍\n(نعم، أسعارنا جيدة!)",
        },
    },
]

# ══════════════════════════════════════════════
#  🎨 КЛАВИАТУРЫ
# ══════════════════════════════════════════════

def main_menu_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📖 الدروس / Уроки", callback_data="lessons")],
        [InlineKeyboardButton("🔤 الأبجدية / Алфавит", callback_data="alphabet")],
        [InlineKeyboardButton("🧠 اختبار / Тест", callback_data="quiz")],
        [InlineKeyboardButton("💬 محادثة / Разговор", callback_data="practice")],
        [InlineKeyboardButton("📊 تقدمي / Мой прогресс", callback_data="progress")],
        [InlineKeyboardButton("ℹ️ مساعدة / Помощь", callback_data="help")],
    ])

def lessons_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🙋 التحيات / Приветствия", callback_data="lesson_greetings")],
        [InlineKeyboardButton("🔢 الأرقام / Числа", callback_data="lesson_numbers")],
        [InlineKeyboardButton("👨‍👩‍👧 العائلة / Семья", callback_data="lesson_family")],
        [InlineKeyboardButton("🍽️ الطعام / Еда", callback_data="lesson_food")],
        [InlineKeyboardButton("💬 عبارات / Фразы", callback_data="lesson_phrases")],
        [InlineKeyboardButton("🎨 الألوان / Цвета", callback_data="lesson_colors")],
        [InlineKeyboardButton("🔙 رجوع / Назад", callback_data="back_main")],
    ])

def back_keyboard(back_to="back_main"):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔙 رجوع / Назад", callback_data=back_to)],
    ])

def quiz_answer_keyboard(options, q_index):
    rows = []
    for opt in options:
        rows.append([InlineKeyboardButton(opt, callback_data=f"answer_{q_index}_{opt}")])
    return InlineKeyboardMarkup(rows)

def practice_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🍽️ في المطعم / В ресторане", callback_data="practice_0")],
        [InlineKeyboardButton("👋 التعارف / Знакомство", callback_data="practice_1")],
        [InlineKeyboardButton("🛒 في المتجر / В магазине", callback_data="practice_2")],
        [InlineKeyboardButton("🔙 رجوع / Назад", callback_data="back_main")],
    ])

# ══════════════════════════════════════════════
#  👤 ДАННЫЕ ПОЛЬЗОВАТЕЛЕЙ (в памяти)
# ══════════════════════════════════════════════

user_data_store: dict = {}

def get_user(user_id: int) -> dict:
    if user_id not in user_data_store:
        user_data_store[user_id] = {
            "score": 0,
            "total_quizzes": 0,
            "correct": 0,
            "lessons_done": set(),
        }
    return user_data_store[user_id]

# ══════════════════════════════════════════════
#  🤖 ОБРАБОТЧИКИ
# ══════════════════════════════════════════════

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name or "صديقي"
    text = (
        f"🇷🇺 *مرحباً {name}!* أهلاً بك في بوت تعلم اللغة الروسية! 🎉\n\n"
        f"*Привет {name}!* Добро пожаловать в бот изучения русского языка!\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "🌟 *ما الذي يمكنك تعلمه هنا؟*\n"
        "   📖 دروس في المفردات والجمل\n"
        "   🔤 الأبجدية الروسية مع النطق\n"
        "   🧠 اختبارات تفاعلية\n"
        "   💬 محادثات تدريبية واقعية\n\n"
        "🌟 *Что можно изучить здесь?*\n"
        "   📖 Уроки лексики и фраз\n"
        "   🔤 Алфавит с произношением\n"
        "   🧠 Интерактивные тесты\n"
        "   💬 Практические разговоры\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "👇 اختر من القائمة / Выберите из меню:"
    )
    await update.message.reply_text(
        text, parse_mode="Markdown", reply_markup=main_menu_keyboard()
    )
    return MAIN_MENU


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    user_id = query.from_user.id
    ud = get_user(user_id)

    # ── Главное меню
    if data == "back_main":
        await query.edit_message_text(
            "🏠 *القائمة الرئيسية / Главное меню*\n\nاختر ما تريد / Выберите раздел:",
            parse_mode="Markdown",
            reply_markup=main_menu_keyboard(),
        )
        return MAIN_MENU

    # ── Список уроков
    elif data == "lessons":
        await query.edit_message_text(
            "📚 *الدروس / Уроки*\n\nاختر درساً / Выберите урок:",
            parse_mode="Markdown",
            reply_markup=lessons_keyboard(),
        )

    # ── Конкретный урок
    elif data.startswith("lesson_"):
        key = data.replace("lesson_", "")
        lesson = LESSONS.get(key)
        if not lesson:
            return
        ud["lessons_done"].add(key)
        lines = [f"*{lesson['title']}*\n"]
        for rus, ara, pron in lesson["content"]:
            lines.append(f"🔹 *{rus}*\n    🇦🇪 {ara}\n    🔊 `[{pron}]`\n")
        lines.append("💡 *نصيحة:* كرر كل كلمة بصوت عالٍ!")
        lines.append("💡 *Совет:* Произносите каждое слово вслух!")
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🧠 اختبر نفسك / Проверь себя", callback_data="quiz")],
            [InlineKeyboardButton("🔙 الدروس / Уроки", callback_data="lessons")],
        ])
        await query.edit_message_text(
            "\n".join(lines), parse_mode="Markdown", reply_markup=keyboard
        )

    # ── Алфавит
    elif data == "alphabet":
        lines = ["*🔤 الأبجدية الروسية / Русский алфавит*\n"]
        for letter, hint in ALPHABET:
            lines.append(f"*{letter}* — {hint}")
        lines.append("\n_٣٣ حرفاً في الأبجدية الروسية_")
        lines.append("_Русский алфавит: 33 буквы_")
        await query.edit_message_text(
            "\n".join(lines), parse_mode="Markdown", reply_markup=back_keyboard()
        )

    # ── Тест
    elif data == "quiz":
        context.user_data["quiz_index"] = 0
        context.user_data["quiz_score"] = 0
        q = QUIZ_QUESTIONS[0]
        text = (
            f"🧠 *اختبار / Тест* — السؤال 1/{len(QUIZ_QUESTIONS)}\n\n"
            f"❓ {q['q']}"
        )
        await query.edit_message_text(
            text, parse_mode="Markdown",
            reply_markup=quiz_answer_keyboard(q["options"], 0)
        )
        return QUIZ

    elif data.startswith("answer_"):
        parts = data.split("_", 2)
        q_index = int(parts[1])
        chosen = parts[2]
        q = QUIZ_QUESTIONS[q_index]

        if chosen == q["answer"]:
            context.user_data["quiz_score"] = context.user_data.get("quiz_score", 0) + 1
            ud["correct"] += 1
            result_text = f"✅ *صحيح! / Правильно!*\n\n`{q['answer']}` — إجابة صحيحة!\n\n"
        else:
            result_text = (
                f"❌ *خطأ! / Неправильно!*\n\n"
                f"الإجابة الصحيحة: `{q['answer']}`\n\n"
            )

        ud["total_quizzes"] += 1
        next_index = q_index + 1

        if next_index < len(QUIZ_QUESTIONS):
            result_text += "السؤال التالي / Следующий вопрос ➡️"
            next_q = QUIZ_QUESTIONS[next_index]
            next_text = (
                f"🧠 *اختبار / Тест* — السؤال {next_index + 1}/{len(QUIZ_QUESTIONS)}\n\n"
                f"❓ {next_q['q']}"
            )
            await query.edit_message_text(result_text, parse_mode="Markdown")
            await query.message.reply_text(
                next_text, parse_mode="Markdown",
                reply_markup=quiz_answer_keyboard(next_q["options"], next_index),
            )
        else:
            score = context.user_data.get("quiz_score", 0)
            total = len(QUIZ_QUESTIONS)
            pct = int(score / total * 100)
            emoji = "🏆" if pct >= 80 else ("👍" if pct >= 50 else "📚")
            final = (
                f"{emoji} *انتهى الاختبار! / Тест завершён!*\n\n"
                f"نتيجتك / Ваш результат: *{score}/{total}* ({pct}%)\n\n"
            )
            if pct == 100:
                final += "🌟 ممتاز جداً! أنت نجم! / Превосходно! Вы звезда!"
            elif pct >= 80:
                final += "🎉 أحسنت! / Отлично! Так держать!"
            elif pct >= 50:
                final += "👍 جيد! راجع الدروس وحاول مجدداً / Хорошо! Повторите уроки."
            else:
                final += "📖 راجع الدروس أكثر / Нужно больше практики!"

            keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 مرة أخرى / Ещё раз", callback_data="quiz")],
                [InlineKeyboardButton("🏠 الرئيسية / Главная", callback_data="back_main")],
            ])
            await query.edit_message_text(final, parse_mode="Markdown", reply_markup=keyboard)
        return QUIZ

    # ── Практика разговора
    elif data == "practice":
        await query.edit_message_text(
            "💬 *تدريب المحادثة / Практика разговора*\n\nاختر موقفاً / Выберите ситуацию:",
            parse_mode="Markdown",
            reply_markup=practice_keyboard(),
        )

    elif data.startswith("practice_"):
        idx = int(data.split("_")[1])
        scenario = CHAT_SCENARIOS[idx]
        context.user_data["scenario_idx"] = idx

        text = (
            f"🎭 *{scenario['scenario']}*\n\n"
            f"💡 *تلميحات / Подсказки:*\n"
        )
        for h in scenario["hints"]:
            text += f"   • {h}\n"
        text += (
            f"\n_اكتب ردّك بالروسية! / Отвечайте по-русски!_\n"
            f"_(اكتب /stop للخروج / Напишите /stop для выхода)_\n\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🤖 *Бот:* {scenario['bot_starts']}"
        )
        await query.edit_message_text(text, parse_mode="Markdown")
        return PRACTICE_CHAT

    # ── Прогресс
    elif data == "progress":
        done = len(ud["lessons_done"])
        total_lessons = len(LESSONS)
        correct = ud["correct"]
        total_q = ud["total_quizzes"]
        pct = int(correct / total_q * 100) if total_q > 0 else 0

        bar_l = "🟩" * done + "⬜" * (total_lessons - done)
        bar_q = "🟨" * min(pct // 10, 10) + "⬜" * (10 - min(pct // 10, 10))

        text = (
            "📊 *تقدمك / Ваш прогресс*\n\n"
            f"📖 الدروس المكتملة / Пройдено уроков:\n"
            f"   {bar_l} {done}/{total_lessons}\n\n"
            f"🧠 دقة الاختبارات / Точность тестов:\n"
            f"   {bar_q} {pct}%\n"
            f"   ({correct} صحيح من {total_q} سؤال)\n\n"
        )
        if done == total_lessons and pct >= 80:
            text += "🏆 *رائع! أنت متقدم جداً! / Отличный результат!*"
        elif done == 0:
            text += "🚀 *ابدأ الآن! / Начните прямо сейчас!*"
        else:
            text += "💪 *استمر في التعلم! / Продолжайте учиться!*"

        await query.edit_message_text(
            text, parse_mode="Markdown", reply_markup=back_keyboard()
        )

    # ── Помощь
    elif data == "help":
        text = (
            "ℹ️ *مساعدة / Помощь*\n\n"
            "📌 *الأوامر / Команды:*\n"
            "   /start — بداية / Начало\n"
            "   /menu — القائمة / Меню\n"
            "   /stop — إيقاف المحادثة / Стоп\n\n"
            "📌 *كيفية الاستخدام / Как пользоваться:*\n"
            "1️⃣ ابدأ بدروس المفردات / Начните с уроков\n"
            "2️⃣ تدرب على الأبجدية / Изучите алфавит\n"
            "3️⃣ اختبر نفسك / Проверьте себя в тесте\n"
            "4️⃣ تحدث مع البوت / Поговорите с ботом\n\n"
            "🌟 *نصيحة يومية / Ежедневный совет:*\n"
            "كرر الكلمات كل يوم ١٥ دقيقة!\n"
            "Повторяйте слова каждый день по 15 минут!"
        )
        await query.edit_message_text(
            text, parse_mode="Markdown", reply_markup=back_keyboard()
        )

    return MAIN_MENU


async def practice_chat_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text_in = update.message.text.lower()
    idx = context.user_data.get("scenario_idx", 0)
    scenario = CHAT_SCENARIOS[idx]

    response = None
    for keyword, reply in scenario["follow_ups"].items():
        if keyword in text_in:
            response = reply
            break

    if response is None:
        fallbacks = [
            "Хорошо! Продолжайте! 👍\n(استمر! أنت تتحسن!)",
            "Молодец! Вы хорошо говорите! 🌟\n(أحسنت! أنت تتحدث جيداً!)",
            "Правильно! Отлично! ✅\n(صحيح! ممتاز!)",
            "Интересно! Продолжайте! 💬\n(مثير للاهتمام! واصل!)",
            "Хорошая попытка! 🙂\n(محاولة جيدة!)",
        ]
        response = random.choice(fallbacks)

    await update.message.reply_text(
        f"🤖 *Бот:* {response}\n\n"
        f"_(/stop للخروج / для выхода)_",
        parse_mode="Markdown",
    )
    return PRACTICE_CHAT


async def stop_practice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.pop("scenario_idx", None)
    await update.message.reply_text(
        "✅ *انتهت المحادثة / Разговор завершён!*\n\n"
        "عودة للقائمة / Возврат в меню:",
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )
    return MAIN_MENU


async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏠 *القائمة الرئيسية / Главное меню*",
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )
    return MAIN_MENU


async def unknown_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤔 لم أفهم / Я не понял!\n\n"
        "استخدم /menu للقائمة / Используйте /menu для меню.",
        reply_markup=main_menu_keyboard(),
    )
    return MAIN_MENU


# ══════════════════════════════════════════════
#  🚀 ЗАПУСК
# ══════════════════════════════════════════════

def main():
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("\n" + "═" * 50)
        print("❌  خطأ / Ошибка: لم يتم إدخال التوكن!")
        print("═" * 50)
        print("\n  الخطوات / Шаги:")
        print("  1. افتح @BotFather في Telegram")
        print("  2. أرسل /newbot واتبع التعليمات")
        print("  3. انسخ التوكن الذي ستحصل عليه")
        print("  4. افتح هذا الملف russian_bot.py")
        print('  5. استبدل "YOUR_BOT_TOKEN_HERE" بالتوكن')
        print("  6. شغّل البوت مرة أخرى\n")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            MAIN_MENU: [
                CallbackQueryHandler(button_handler),
                CommandHandler("menu", menu_command),
                MessageHandler(filters.TEXT & ~filters.COMMAND, unknown_message),
            ],
            QUIZ: [
                CallbackQueryHandler(button_handler),
            ],
            PRACTICE_CHAT: [
                CommandHandler("stop", stop_practice),
                MessageHandler(filters.TEXT & ~filters.COMMAND, practice_chat_handler),
            ],
        },
        fallbacks=[
            CommandHandler("start", start),
            CommandHandler("stop", stop_practice),
            CommandHandler("menu", menu_command),
        ],
    )

    app.add_handler(conv)

    print("\n" + "═" * 50)
    print("🤖  البوت يعمل الآن! / Бот запущен!")
    print("    اضغط Ctrl+C للإيقاف / Ctrl+C для остановки")
    print("═" * 50 + "\n")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
