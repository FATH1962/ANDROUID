[app]

# عنوان التطبيق
title = التطبيق الشامل

# اسم الحزمة
package.name = multifunctionapp

# اسم المجال
package.domain = org.example

# إصدار التطبيق
version = 1.0

# رمز الإصدار
version.code = 1

# مصدر التطبيق
source.dir = .

# الدخول الرئيسي
source.main = main.py

# نظام التشغيل المستهدف
osx.python_version = 3
osx.kivy_version = 2.1.0

# --- التعديلات الجوهرية هنا ---

# إصدار Android API المستهدف (يجب أن يكون 33 حالياً)
android.api = 33

# إصدار NDK المستقر والمطلوب
android.ndk = 25b

# أدنى إصدار أندرويد يعمل عليه التطبيق
android.minapi = 21

# إصدار API الخاص بالـ NDK
android.ndk_api = 21

# ------------------------------

# أذونات Android
android.permissions = INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE, RECORD_AUDIO

# ميزات Android
android.features = android.hardware.microphone

# مكتبات Python المطلوبة (تأكد من إضافة المكونات الضرورية)
requirements = python3, kivy==2.1.0, arabic-reshaper, python-bidi, plyer, hostpython3

# المكتبات المطلوبة للصوت
android.add_libs_arm64_v8a = libopenal.so
android.add_libs_armeabi_v7a = libopenal.so
android.add_libs_x86 = libopenal.so
android.add_libs_x86_64 = libopenal.so

# تهيئة التطبيق
android.entrypoint = org.kivy.android.PythonActivity

# رمز البداية
android.bootstrap = sdl2

# قواعد التجميع (تأكد من دعم الهواتف الحديثة)
android.archs = arm64-v8a, armeabi-v7a

# تهيئة التطبيق الرئيسي
fullscreen = 0
orientation = portrait