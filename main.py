#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تطبيق متعدد الوظائف المحسّن للجوال
Enhanced Multi-Function App for Mobile
"""

import os
import json
import math
import struct
import wave
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.popup import Popup
from kivy.uix.spinner import Spinner
from kivy.uix.switch import Switch
from kivy.uix.slider import Slider
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.metrics import dp, sp
from kivy.utils import get_color_from_hex
from kivy.core.window import Window
from kivy.core.text import LabelBase
from kivy.resources import resource_add_path

# محاولة استيراد مكتبات تحسين العربية
try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    HAS_ARABIC_SUPPORT = True
    print("✓ مكتبات تحسين العربية مثبتة")
except ImportError:
    print("⚠ تحذير: لم يتم العثور على مكتبات تحسين العربية.")
    print("لتحسين عرض العربية، قم بتثبيت: pip install arabic-reshaper python-bidi")
    HAS_ARABIC_SUPPORT = False

# إضافة مسار للخطوط العربية
try:
    resource_add_path(os.path.dirname(os.path.abspath(__file__)))
except:
    pass

# تسجيل الخطوط العربية
ARABIC_FONT = None
if os.path.exists('arial.ttf'):
    try:
        LabelBase.register(name='ArabicFont', fn_regular='arial.ttf')
        ARABIC_FONT = 'ArabicFont'
        print("✓ تم تسجيل الخط العربي: arial.ttf")
    except:
        ARABIC_FONT = None
        print("⚠ لم يتمكن من تسجيل الخط العربي")

# إعدادات النافذة للجوال
Window.size = (400, 700)

# دالة لتحسين النص العربي
def fix_arabic(text):
    """يقوم بربط الحروف العربية وتعديل اتجاه النص"""
    if not text or not HAS_ARABIC_SUPPORT:
        return text
    
    try:
        # يتأكد من أن النص عربي أولاً
        if any('\u0600' <= c <= '\u06FF' for c in text):
            # يقوم بربط الحروف المقطعة ببعضها
            reshaped_text = arabic_reshaper.reshape(text)
            # يقوم بعكس اتجاه النص ليظهر من اليمين لليسار
            return get_display(reshaped_text)
    except Exception as e:
        print(f"⚠ خطأ في تحسين النص العربي: {e}")
    
    return text

# ترجمات النصوص
TRANSLATIONS = {
    'ar': {
        'app_title': 'التطبيق الشامل',
        'calculator': 'آلة حاسبة',
        'clock': 'الساعة',
        'alarm': 'المنبه',
        'timer': 'المؤقت',
        'reminders': 'التذكيرات',
        'notepad': 'المفكرة',
        'settings': 'الإعدادات',
        'new': 'جديد',
        'open': 'فتح',
        'save': 'حفظ',
        'delete': 'حذف',
        'clear': 'مسح',
        'start': 'ابدأ',
        'pause': 'إيقاف مؤقت',
        'reset': 'إعادة تعيين',
        'add': 'إضافة',
        'ready': 'جاهز',
        'error': 'خطأ',
        'time': 'الوقت',
        'date': 'التاريخ',
        'alarm_time': 'وقت المنبه',
        'alarm_name': 'اسم المنبه',
        'sound': 'الصوت',
        'hours': 'ساعات',
        'minutes': 'دقائق',
        'seconds': 'ثواني',
        'stop': 'إيقاف',
        'language': 'اللغة',
        'theme': 'المظهر',
        'save_settings': 'حفظ الإعدادات',
        'reset_default': 'استعادة الافتراضية',
        'enable_sounds': 'تفعيل الأصوات',
        'enable_notifications': 'تفعيل الإشعارات',
        'font_size': 'حجم الخط',
    },
    'en': {
        'app_title': 'Multi App',
        'calculator': 'Calculator',
        'clock': 'Clock',
        'alarm': 'Alarm',
        'timer': 'Timer',
        'reminders': 'Reminders',
        'notepad': 'Notepad',
        'settings': 'Settings',
        'new': 'New',
        'open': 'Open',
        'save': 'Save',
        'delete': 'Delete',
        'clear': 'Clear',
        'start': 'Start',
        'pause': 'Pause',
        'reset': 'Reset',
        'add': 'Add',
        'ready': 'Ready',
        'error': 'Error',
        'time': 'Time',
        'date': 'Date',
        'alarm_time': 'Alarm Time',
        'alarm_name': 'Alarm Name',
        'sound': 'Sound',
        'hours': 'Hours',
        'minutes': 'Minutes',
        'seconds': 'Seconds',
        'stop': 'Stop',
        'language': 'Language',
        'theme': 'Theme',
        'save_settings': 'Save Settings',
        'reset_default': 'Reset to Default',
        'enable_sounds': 'Enable Sounds',
        'enable_notifications': 'Enable Notifications',
        'font_size': 'Font Size',
    }
}

# ألوان الثيمات
THEMES = {
    'dark_blue': {
        'name': 'أزرق داكن',
        'primary': '#00d4ff',
        'secondary': '#06ffa5',
        'accent': '#8338ec',
        'warning': '#ff006e',
        'info': '#fb5607',
        'button': '#3a86ff',
        'background': '#0f0f1e',
        'surface': '#1a1a2e',
        'text': '#ffffff',
    },
    'dark_purple': {
        'name': 'بنفسجي داكن',
        'primary': '#bb86fc',
        'secondary': '#03dac6',
        'accent': '#cf6679',
        'warning': '#f44336',
        'info': '#ff9800',
        'button': '#6200ea',
        'background': '#121212',
        'surface': '#1e1e1e',
        'text': '#ffffff',
    },
    'ocean': {
        'name': 'محيط',
        'primary': '#00b4d8',
        'secondary': '#90e0ef',
        'accent': '#0077b6',
        'warning': '#e63946',
        'info': '#f4a261',
        'button': '#0096c7',
        'background': '#03045e',
        'surface': '#023e8a',
        'text': '#ffffff',
    },
}


class ArabicLabel(Label):
    """تسمية مخصصة للعربية مع دعم ربط الحروف"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.halign = 'right'
        self.valign = 'middle'
        self.shorten = False
        self.markup = False
        
        # تحديد الخط العربي إذا كان متوفراً
        if ARABIC_FONT:
            self.font_name = ARABIC_FONT
    
    def set_arabic_text(self, text):
        """تعيين نص عربي مع تحسينه"""
        if HAS_ARABIC_SUPPORT and text:
            self.text = fix_arabic(text)
        else:
            self.text = text


class ArabicButton(Button):
    """زر مخصص للعربية مع دعم ربط الحروف"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.halign = 'center'
        self.valign = 'middle'
        
        # تحديد الخط العربي إذا كان متوفراً
        if ARABIC_FONT:
            self.font_name = ARABIC_FONT
    
    def set_arabic_text(self, text):
        """تعيين نص عربي مع تحسينه"""
        if HAS_ARABIC_SUPPORT and text:
            self.text = fix_arabic(text)
        else:
            self.text = text


class SettingsManager:
    """مدير الإعدادات"""
    
    def __init__(self):
        self.settings_file = 'mobile_settings.json'
        self.load_settings()
    
    def load_settings(self):
        default_settings = {
            'language': 'ar',
            'theme': 'dark_blue',
            'font_size': 18,
            'auto_save': True,
            'sound_enabled': True,
            'notifications_enabled': True,
        }
        
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    default_settings.update(loaded)
        except:
            pass
        
        self.data = default_settings
    
    def save_settings(self):
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
            return True
        except:
            return False
    
    def get(self, key, default=None):
        return self.data.get(key, default)
    
    def set(self, key, value):
        self.data[key] = value
        self.save_settings()
    
    def get_translation(self, key):
        lang = self.get('language', 'ar')
        translated = TRANSLATIONS.get(lang, {}).get(key, key)
        
        # تحسين النص العربي إذا كان باللغة العربية
        if lang == 'ar' and HAS_ARABIC_SUPPORT:
            return fix_arabic(translated)
        
        return translated
    
    def get_theme(self):
        theme_name = self.get('theme', 'dark_blue')
        return THEMES.get(theme_name, THEMES['dark_blue'])


class CalculatorTab(BoxLayout):
    """تبويب الآلة الحاسبة"""
    
    def __init__(self, settings, **kwargs):
        super().__init__(**kwargs)
        self.settings = settings
        self.orientation = 'vertical'
        self.spacing = dp(5)
        self.padding = [dp(10), dp(10), dp(10), dp(10)]
        
        self.current_value = ""
        self.operator = ""
        self.previous_value = ""
        
        self.init_ui()
    
    def init_ui(self):
        theme = self.settings.get_theme()
        
        # شاشة العرض
        self.display = TextInput(
            text='',
            readonly=True,
            halign='right',
            font_size=sp(28),
            size_hint=(1, None),
            height=dp(70),
            background_color=get_color_from_hex(theme['surface']),
            foreground_color=get_color_from_hex(theme['secondary']),
            background_normal='',
            background_active='',
            write_tab=False,
            multiline=False,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(self.display)
        
        # شبكة الأزرار
        grid = GridLayout(cols=4, spacing=dp(3), size_hint=(1, 1))
        
        buttons = [
            ('C', theme['warning']), ('←', theme['info']), ('/', theme['accent']), ('×', theme['accent']),
            ('7', theme['button']), ('8', theme['button']), ('9', theme['button']), ('-', theme['accent']),
            ('4', theme['button']), ('5', theme['button']), ('6', theme['button']), ('+', theme['accent']),
            ('1', theme['button']), ('2', theme['button']), ('3', theme['button']), ('=', theme['secondary']),
            ('0', theme['button']), ('.', theme['button']), ('√', theme['accent']), ('AC', theme['warning']),
        ]
        
        for text, color in buttons:
            btn = Button(
                text=text,
                size_hint=(1, 1),
                background_color=get_color_from_hex(color),
                color=get_color_from_hex('#ffffff'),
                font_size=sp(20),
                bold=True,
                font_name=ARABIC_FONT if ARABIC_FONT else None
            )
            btn.bind(on_press=lambda instance, t=text: self.on_button_press(t))
            grid.add_widget(btn)
        
        self.add_widget(grid)
    
    def on_button_press(self, text):
        if text.isdigit() or text == '.':
            self.current_value += text
            self.display.text = self.current_value
        elif text in ['/', '×', '-', '+']:
            if self.current_value:
                self.previous_value = self.current_value
                self.current_value = ""
                self.operator = text
        elif text == '=':
            if self.previous_value and self.current_value and self.operator:
                try:
                    prev = float(self.previous_value)
                    curr = float(self.current_value)
                    
                    if self.operator == '+':
                        result = prev + curr
                    elif self.operator == '-':
                        result = prev - curr
                    elif self.operator == '×':
                        result = prev * curr
                    elif self.operator == '/':
                        if curr == 0:
                            self.display.text = self.settings.get_translation('error')
                            return
                        result = prev / curr
                    
                    if result == int(result):
                        self.display.text = str(int(result))
                        self.current_value = str(int(result))
                    else:
                        self.display.text = str(round(result, 6))
                        self.current_value = str(round(result, 6))
                    
                    self.previous_value = ""
                    self.operator = ""
                except:
                    self.display.text = self.settings.get_translation('error')
        elif text == 'C' or text == 'AC':
            self.current_value = ""
            self.previous_value = ""
            self.operator = ""
            self.display.text = ""
        elif text == '←':
            self.current_value = self.current_value[:-1]
            self.display.text = self.current_value
        elif text == '√':
            if self.current_value:
                try:
                    value = float(self.current_value)
                    if value < 0:
                        self.display.text = self.settings.get_translation('error')
                        return
                    result = value ** 0.5
                    self.display.text = str(round(result, 6))
                    self.current_value = str(round(result, 6))
                except:
                    self.display.text = self.settings.get_translation('error')


class ClockTab(BoxLayout):
    """تبويب الساعة"""
    
    def __init__(self, settings, **kwargs):
        super().__init__(**kwargs)
        self.settings = settings
        self.orientation = 'vertical'
        self.spacing = dp(15)
        self.padding = [dp(20), dp(20), dp(20), dp(20)]
        
        self.init_ui()
        Clock.schedule_interval(self.update_time, 1)
    
    def init_ui(self):
        theme = self.settings.get_theme()
        
        # عنوان التبويب
        title_text = self.settings.get_translation('clock')
        title = Label(
            text=title_text,
            font_size=sp(22),
            size_hint=(1, None),
            height=dp(40),
            color=get_color_from_hex(theme['primary']),
            bold=True,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(title)
        
        # عرض الوقت
        self.time_label = Label(
            text='00:00:00',
            font_size=sp(42),
            size_hint=(1, None),
            height=dp(100),
            color=get_color_from_hex(theme['secondary']),
            bold=True
        )
        self.add_widget(self.time_label)
        
        # عرض التاريخ
        self.date_label = Label(
            text='2000-01-01',
            font_size=sp(24),
            size_hint=(1, None),
            height=dp(50),
            color=get_color_from_hex(theme['warning']),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(self.date_label)
        
        # يوم الأسبوع
        self.day_label = Label(
            text='الأحد',
            font_size=sp(18),
            size_hint=(1, None),
            height=dp(40),
            color=get_color_from_hex(theme['accent']),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(self.day_label)
        
        self.update_time()
    
    def update_time(self, dt=None):
        now = datetime.now()
        
        # الوقت
        self.time_label.text = now.strftime('%H:%M:%S')
        
        # التاريخ
        self.date_label.text = now.strftime('%Y/%m/%d')
        
        # يوم الأسبوع
        days_ar = ['الأحد', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت']
        days_en = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        
        lang = self.settings.get('language', 'ar')
        if lang == 'ar':
            day_name = days_ar[now.weekday()]
            if HAS_ARABIC_SUPPORT:
                day_name = fix_arabic(day_name)
        else:
            day_name = days_en[now.weekday()]
        
        self.day_label.text = f"📅 {day_name}"


class AlarmTab(BoxLayout):
    """تبويب المنبه"""
    
    def __init__(self, settings, **kwargs):
        super().__init__(**kwargs)
        self.settings = settings
        self.orientation = 'vertical'
        self.spacing = dp(10)
        self.padding = [dp(10), dp(10), dp(10), dp(10)]
        
        self.alarms = []
        self.sound = None
        
        self.init_ui()
        self.load_alarms()
        Clock.schedule_interval(self.check_alarms, 60)
    
    def init_ui(self):
        theme = self.settings.get_theme()
        
        # العنوان
        title_text = self.settings.get_translation('alarm')
        title = Label(
            text=title_text,
            font_size=sp(20),
            size_hint=(1, None),
            height=dp(40),
            color=get_color_from_hex(theme['warning']),
            bold=True,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(title)
        
        # إضافة منبه جديد
        add_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(50), spacing=dp(5))
        
        # اختيار الوقت
        time_label_text = self.settings.get_translation('alarm_time') + ':'
        time_label = Label(
            text=time_label_text,
            size_hint=(0.3, 1),
            color=get_color_from_hex(theme['text']),
            font_size=sp(14),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        add_layout.add_widget(time_label)
        
        self.time_input = TextInput(
            text='08:00',
            multiline=False,
            size_hint=(0.4, 1),
            font_size=sp(16),
            background_color=get_color_from_hex(theme['surface']),
            foreground_color=get_color_from_hex(theme['secondary']),
            halign='center'
        )
        add_layout.add_widget(self.time_input)
        
        # زر الإضافة
        add_text = '➕'
        add_btn = Button(
            text=add_text,
            size_hint=(0.3, 1),
            background_color=get_color_from_hex(theme['secondary']),
            color=get_color_from_hex('#ffffff'),
            font_size=sp(18)
        )
        add_btn.bind(on_press=self.add_alarm)
        add_layout.add_widget(add_btn)
        
        self.add_widget(add_layout)
        
        # اسم المنبه
        name_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(50), spacing=dp(5))
        
        name_label_text = self.settings.get_translation('alarm_name') + ':'
        name_label = Label(
            text=name_label_text,
            size_hint=(0.3, 1),
            color=get_color_from_hex(theme['text']),
            font_size=sp(14),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        name_layout.add_widget(name_label)
        
        self.name_input = TextInput(
            text='',
            multiline=False,
            size_hint=(0.7, 1),
            font_size=sp(16),
            background_color=get_color_from_hex(theme['surface']),
            foreground_color=get_color_from_hex(theme['text']),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        name_layout.add_widget(self.name_input)
        
        self.add_widget(name_layout)
        
        # قائمة المنبهات
        scroll = ScrollView(size_hint=(1, 1))
        self.alarms_list = GridLayout(cols=1, spacing=dp(5), size_hint_y=None)
        self.alarms_list.bind(minimum_height=self.alarms_list.setter('height'))
        scroll.add_widget(self.alarms_list)
        self.add_widget(scroll)
        
        # زر حذف الكل
        clear_text = '🗑️ ' + self.settings.get_translation('clear')
        clear_btn = Button(
            text=clear_text,
            size_hint=(1, None),
            height=dp(45),
            background_color=get_color_from_hex(theme['warning']),
            color=get_color_from_hex('#ffffff'),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        clear_btn.bind(on_press=self.clear_all_alarms)
        self.add_widget(clear_btn)
    
    def add_alarm(self, instance):
        time = self.time_input.text
        name = self.name_input.text or self.settings.get_translation('alarm')
        
        if not time or ':' not in time:
            self.show_error('الوقت غير صحيح')
            return
        
        alarm = {
            'time': time,
            'name': name,
            'enabled': True
        }
        
        self.alarms.append(alarm)
        self.update_alarms_list()
        self.save_alarms()
        self.name_input.text = ''
        self.time_input.text = '08:00'
    
    def update_alarms_list(self):
        self.alarms_list.clear_widgets()
        
        for i, alarm in enumerate(self.alarms):
            item_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(50))
            
            status = '✅' if alarm['enabled'] else '❌'
            alarm_text = f"{status} {alarm['time']} - {alarm['name'][:15]}"
            
            if HAS_ARABIC_SUPPORT:
                alarm_text = fix_arabic(alarm_text)
            
            label = Label(
                text=alarm_text,
                size_hint=(0.7, 1),
                color=get_color_from_hex(self.settings.get_theme()['text']),
                font_size=sp(16),
                font_name=ARABIC_FONT if ARABIC_FONT else None
            )
            item_layout.add_widget(label)
            
            # زر التبديل
            toggle_text = '🔁' if alarm['enabled'] else '▶️'
            toggle_btn = Button(
                text=toggle_text,
                size_hint=(0.15, 1),
                background_color=get_color_from_hex(self.settings.get_theme()['info']),
                color=get_color_from_hex('#ffffff'),
                font_size=sp(14)
            )
            toggle_btn.bind(on_press=lambda instance, idx=i: self.toggle_alarm(idx))
            item_layout.add_widget(toggle_btn)
            
            # زر الحذف
            delete_btn = Button(
                text='✖️',
                size_hint=(0.15, 1),
                background_color=get_color_from_hex(self.settings.get_theme()['warning']),
                color=get_color_from_hex('#ffffff'),
                font_size=sp(14)
            )
            delete_btn.bind(on_press=lambda instance, idx=i: self.delete_alarm(idx))
            item_layout.add_widget(delete_btn)
            
            self.alarms_list.add_widget(item_layout)
    
    def delete_alarm(self, index):
        if 0 <= index < len(self.alarms):
            self.alarms.pop(index)
            self.update_alarms_list()
            self.save_alarms()
    
    def toggle_alarm(self, index):
        if 0 <= index < len(self.alarms):
            self.alarms[index]['enabled'] = not self.alarms[index]['enabled']
            self.update_alarms_list()
            self.save_alarms()
    
    def clear_all_alarms(self, instance):
        if self.alarms:
            self.alarms = []
            self.update_alarms_list()
            self.save_alarms()
    
    def check_alarms(self, dt):
        if not self.settings.get('sound_enabled', True):
            return
        
        current_time = datetime.now().strftime('%H:%M')
        for alarm in self.alarms:
            if alarm['enabled'] and alarm['time'] == current_time:
                self.trigger_alarm(alarm)
                alarm['enabled'] = False
                self.update_alarms_list()
                self.save_alarms()
                break
    
    def trigger_alarm(self, alarm):
        # تشغيل الصوت
        if self.settings.get('sound_enabled', True):
            try:
                self.sound = SoundLoader.load('alarm.wav')
                if not self.sound:
                    # صوت افتراضي إذا لم يوجد ملف
                    pass
                if self.sound:
                    self.sound.play()
            except:
                pass
        
        # إظهار التنبيه
        popup_title = '⏰ ' + self.settings.get_translation('alarm')
        popup = Popup(
            title=popup_title,
            size_hint=(0.8, 0.4)
        )
        
        content = BoxLayout(orientation='vertical', spacing=dp(10))
        
        alarm_text = f'🔔 {alarm["name"]}\n{self.settings.get_translation("time")}: {alarm["time"]}'
        if HAS_ARABIC_SUPPORT:
            alarm_text = fix_arabic(alarm_text)
        
        content.add_widget(Label(
            text=alarm_text,
            font_size=sp(18),
            halign='center',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        
        stop_text = '⏹️ ' + self.settings.get_translation('stop')
        stop_btn = Button(
            text=stop_text,
            size_hint=(1, None),
            height=dp(50),
            background_color=get_color_from_hex(self.settings.get_theme()['secondary']),
            color=get_color_from_hex('#ffffff'),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        stop_btn.bind(on_press=lambda x: popup.dismiss())
        content.add_widget(stop_btn)
        
        popup.content = content
        popup.open()
    
    def show_error(self, message):
        error_title = self.settings.get_translation('error')
        if HAS_ARABIC_SUPPORT:
            message = fix_arabic(message)
            error_title = fix_arabic(error_title)
        
        popup = Popup(
            title=error_title,
            content=Label(text=message, font_name=ARABIC_FONT if ARABIC_FONT else None),
            size_hint=(0.7, 0.3)
        )
        popup.open()
    
    def save_alarms(self):
        try:
            with open('mobile_alarms.json', 'w', encoding='utf-8') as f:
                json.dump(self.alarms, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    def load_alarms(self):
        try:
            if os.path.exists('mobile_alarms.json'):
                with open('mobile_alarms.json', 'r', encoding='utf-8') as f:
                    self.alarms = json.load(f)
                    self.update_alarms_list()
        except:
            pass


class TimerTab(BoxLayout):
    """تبويب المؤقت"""
    
    def __init__(self, settings, **kwargs):
        super().__init__(**kwargs)
        self.settings = settings
        self.orientation = 'vertical'
        self.spacing = dp(15)
        self.padding = [dp(15), dp(15), dp(15), dp(15)]
        
        self.remaining_time = 0
        self.is_running = False
        self.sound = None
        
        self.init_ui()
    
    def init_ui(self):
        theme = self.settings.get_theme()
        
        # العنوان
        title_text = self.settings.get_translation('timer')
        title = Label(
            text=title_text,
            font_size=sp(22),
            size_hint=(1, None),
            height=dp(40),
            color=get_color_from_hex(theme['accent']),
            bold=True,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(title)
        
        # عرض المؤقت
        self.display = Label(
            text='00:00:00',
            font_size=sp(42),
            size_hint=(1, None),
            height=dp(100),
            color=get_color_from_hex(theme['primary']),
            bold=True
        )
        self.add_widget(self.display)
        
        # أدوات التحكم الزمني
        time_controls = BoxLayout(orientation='vertical', spacing=dp(10), size_hint=(1, None), height=dp(150))
        
        # الساعات
        hours_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        hours_label_text = self.settings.get_translation('hours') + ':'
        hours_layout.add_widget(Label(
            text=hours_label_text,
            size_hint=(0.3, 1),
            color=get_color_from_hex(theme['text']),
            font_size=sp(16),
            halign='right',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        self.hours_input = TextInput(
            text='0',
            multiline=False,
            input_filter='int',
            font_size=sp(18),
            halign='center',
            size_hint=(0.7, 1),
            background_color=get_color_from_hex(theme['surface']),
            foreground_color=get_color_from_hex(theme['secondary'])
        )
        hours_layout.add_widget(self.hours_input)
        time_controls.add_widget(hours_layout)
        
        # الدقائق
        minutes_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        minutes_label_text = self.settings.get_translation('minutes') + ':'
        minutes_layout.add_widget(Label(
            text=minutes_label_text,
            size_hint=(0.3, 1),
            color=get_color_from_hex(theme['text']),
            font_size=sp(16),
            halign='right',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        self.minutes_input = TextInput(
            text='0',
            multiline=False,
            input_filter='int',
            font_size=sp(18),
            halign='center',
            size_hint=(0.7, 1),
            background_color=get_color_from_hex(theme['surface']),
            foreground_color=get_color_from_hex(theme['secondary'])
        )
        minutes_layout.add_widget(self.minutes_input)
        time_controls.add_widget(minutes_layout)
        
        # الثواني
        seconds_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(50))
        seconds_label_text = self.settings.get_translation('seconds') + ':'
        seconds_layout.add_widget(Label(
            text=seconds_label_text,
            size_hint=(0.3, 1),
            color=get_color_from_hex(theme['text']),
            font_size=sp(16),
            halign='right',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        self.seconds_input = TextInput(
            text='0',
            multiline=False,
            input_filter='int',
            font_size=sp(18),
            halign='center',
            size_hint=(0.7, 1),
            background_color=get_color_from_hex(theme['surface']),
            foreground_color=get_color_from_hex(theme['secondary'])
        )
        seconds_layout.add_widget(self.seconds_input)
        time_controls.add_widget(seconds_layout)
        
        self.add_widget(time_controls)
        
        # أزرار التحكم
        buttons = GridLayout(cols=3, spacing=dp(10), size_hint=(1, None), height=dp(60))
        
        self.start_btn = Button(
            text='▶️',
            background_color=get_color_from_hex(theme['secondary']),
            color=get_color_from_hex('#ffffff'),
            font_size=sp(18)
        )
        self.start_btn.bind(on_press=self.start_timer)
        buttons.add_widget(self.start_btn)
        
        self.pause_btn = Button(
            text='⏸️',
            background_color=get_color_from_hex(theme['info']),
            color=get_color_from_hex('#ffffff'),
            font_size=sp(18)
        )
        self.pause_btn.bind(on_press=self.pause_timer)
        buttons.add_widget(self.pause_btn)
        
        self.reset_btn = Button(
            text='🔄',
            background_color=get_color_from_hex(theme['warning']),
            color=get_color_from_hex('#ffffff'),
            font_size=sp(18)
        )
        self.reset_btn.bind(on_press=self.reset_timer)
        buttons.add_widget(self.reset_btn)
        
        self.add_widget(buttons)
        
        # تسميات الأزرار
        label_layout = GridLayout(cols=3, spacing=dp(10), size_hint=(1, None), height=dp(30))
        
        start_label_text = self.settings.get_translation('start')
        start_label = Label(
            text=start_label_text,
            font_size=sp(12),
            color=get_color_from_hex(theme['text']),
            halign='center',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        label_layout.add_widget(start_label)
        
        pause_label_text = self.settings.get_translation('pause')
        pause_label = Label(
            text=pause_label_text,
            font_size=sp(12),
            color=get_color_from_hex(theme['text']),
            halign='center',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        label_layout.add_widget(pause_label)
        
        reset_label_text = self.settings.get_translation('reset')
        reset_label = Label(
            text=reset_label_text,
            font_size=sp(12),
            color=get_color_from_hex(theme['text']),
            halign='center',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        label_layout.add_widget(reset_label)
        
        self.add_widget(label_layout)
    
    def start_timer(self, instance):
        if not self.is_running:
            if self.remaining_time == 0:
                try:
                    hours = int(self.hours_input.text or 0)
                    minutes = int(self.minutes_input.text or 0)
                    seconds = int(self.seconds_input.text or 0)
                    self.remaining_time = hours * 3600 + minutes * 60 + seconds
                    
                    if self.remaining_time <= 0:
                        return
                except:
                    self.remaining_time = 0
                    return
            
            self.is_running = True
            self.start_btn.disabled = True
            self.pause_btn.disabled = False
            Clock.schedule_interval(self.update_timer, 1)
    
    def pause_timer(self, instance):
        self.is_running = False
        self.start_btn.disabled = False
        self.pause_btn.disabled = True
    
    def reset_timer(self, instance):
        self.is_running = False
        self.remaining_time = 0
        self.display.text = '00:00:00'
        self.start_btn.disabled = False
        self.pause_btn.disabled = True
        Clock.unschedule(self.update_timer)
    
    def update_timer(self, dt):
        if self.is_running and self.remaining_time > 0:
            self.remaining_time -= 1
            hours = self.remaining_time // 3600
            minutes = (self.remaining_time % 3600) // 60
            seconds = self.remaining_time % 60
            self.display.text = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            
            if self.remaining_time == 0:
                self.is_running = False
                self.start_btn.disabled = False
                self.pause_btn.disabled = True
                Clock.unschedule(self.update_timer)
                self.timer_finished()
    
    def timer_finished(self):
        # تشغيل الصوت
        if self.settings.get('sound_enabled', True):
            try:
                self.sound = SoundLoader.load('beep.wav')
                if self.sound:
                    self.sound.play()
            except:
                pass
        
        # إظهار التنبيه
        if self.settings.get('notifications_enabled', True):
            popup_title = '⏱️ ' + self.settings.get_translation('timer')
            popup = Popup(
                title=popup_title,
                size_hint=(0.8, 0.4)
            )
            
            content = BoxLayout(orientation='vertical', spacing=dp(10))
            
            timer_text = '⏰ ' + self.settings.get_translation('timer') + '!'
            if HAS_ARABIC_SUPPORT:
                timer_text = fix_arabic(timer_text)
            
            content.add_widget(Label(
                text=timer_text,
                font_size=sp(20),
                halign='center',
                font_name=ARABIC_FONT if ARABIC_FONT else None
            ))
            
            ok_btn = Button(
                text='OK',
                size_hint=(1, None),
                height=dp(50),
                background_color=get_color_from_hex(self.settings.get_theme()['secondary']),
                color=get_color_from_hex('#ffffff')
            )
            ok_btn.bind(on_press=lambda x: popup.dismiss())
            content.add_widget(ok_btn)
            
            popup.content = content
            popup.open()


class NotepadTab(BoxLayout):
    """تبويب المفكرة"""
    
    def __init__(self, settings, **kwargs):
        super().__init__(**kwargs)
        self.settings = settings
        self.orientation = 'vertical'
        self.spacing = dp(5)
        self.padding = [dp(10), dp(10), dp(10), dp(10)]
        
        self.current_file = None
        
        self.init_ui()
    
    def init_ui(self):
        theme = self.settings.get_theme()
        font_size = self.settings.get('font_size', 18)
        
        # شريط الأدوات
        toolbar = GridLayout(cols=3, size_hint=(1, None), height=dp(50), spacing=dp(5))
        
        buttons = [
            (self.settings.get_translation('new'), theme['button']),
            (self.settings.get_translation('save'), theme['secondary']),
            (self.settings.get_translation('clear'), theme['warning'])
        ]
        
        for text, color in buttons:
            btn = Button(
                text=text,
                size_hint=(1, 1),
                background_color=get_color_from_hex(color),
                color=get_color_from_hex('#ffffff'),
                font_size=sp(14),
                font_name=ARABIC_FONT if ARABIC_FONT else None
            )
            
            if text == self.settings.get_translation('new'):
                btn.bind(on_press=self.new_file)
            elif text == self.settings.get_translation('save'):
                btn.bind(on_press=self.save_file)
            else:
                btn.bind(on_press=self.clear_text)
            
            toolbar.add_widget(btn)
        
        self.add_widget(toolbar)
        
        # منطقة النص
        self.text_input = TextInput(
            text='',
            size_hint=(1, 1),
            background_color=get_color_from_hex(theme['surface']),
            foreground_color=get_color_from_hex(theme['text']),
            font_size=sp(font_size),
            multiline=True,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(self.text_input)
        
        # شريط الحالة
        status_text = self.settings.get_translation('ready')
        self.status_label = Label(
            text=status_text,
            size_hint=(1, None),
            height=dp(30),
            color=get_color_from_hex(theme['secondary']),
            font_size=sp(12),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.add_widget(self.status_label)
    
    def new_file(self, instance):
        if self.text_input.text.strip():
            self.show_confirmation(
                self.settings.get_translation('save') + '؟',
                self.save_and_clear
            )
        else:
            self.clear_text(None)
    
    def save_file(self, instance):
        try:
            filename = 'notepad.txt'
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.text_input.text)
            self.current_file = filename
            
            status_text = f"{self.settings.get_translation('save')} ✓"
            if HAS_ARABIC_SUPPORT:
                status_text = fix_arabic(status_text)
            
            self.status_label.text = status_text
        except Exception as e:
            error_text = f"{self.settings.get_translation('error')}: {str(e)[:20]}"
            if HAS_ARABIC_SUPPORT:
                error_text = fix_arabic(error_text)
            
            self.status_label.text = error_text
    
    def save_and_clear(self):
        self.save_file(None)
        self.clear_text(None)
    
    def clear_text(self, instance):
        self.text_input.text = ''
        self.current_file = None
        
        status_text = self.settings.get_translation('ready') + ' ✓'
        if HAS_ARABIC_SUPPORT:
            status_text = fix_arabic(status_text)
        
        self.status_label.text = status_text
    
    def show_confirmation(self, message, callback):
        if HAS_ARABIC_SUPPORT:
            message = fix_arabic(message)
        
        popup = Popup(
            title=message,
            size_hint=(0.8, 0.3)
        )
        
        content = BoxLayout(orientation='vertical', spacing=dp(10))
        content.add_widget(Label(
            text=message, 
            font_size=sp(16), 
            halign='center',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        
        buttons = GridLayout(cols=2, spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        yes_text = 'نعم'
        if HAS_ARABIC_SUPPORT:
            yes_text = fix_arabic(yes_text)
        
        yes_btn = Button(
            text=yes_text,
            background_color=get_color_from_hex(self.settings.get_theme()['secondary']),
            color=get_color_from_hex('#ffffff'),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        yes_btn.bind(on_press=lambda x: (callback(), popup.dismiss()))
        buttons.add_widget(yes_btn)
        
        no_text = 'لا'
        if HAS_ARABIC_SUPPORT:
            no_text = fix_arabic(no_text)
        
        no_btn = Button(
            text=no_text,
            background_color=get_color_from_hex(self.settings.get_theme()['warning']),
            color=get_color_from_hex('#ffffff'),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        no_btn.bind(on_press=lambda x: popup.dismiss())
        buttons.add_widget(no_btn)
        
        content.add_widget(buttons)
        popup.content = content
        popup.open()


class SettingsTab(BoxLayout):
    """تبويب الإعدادات"""
    
    def __init__(self, settings, main_app, **kwargs):
        super().__init__(**kwargs)
        self.settings = settings
        self.main_app = main_app
        self.orientation = 'vertical'
        self.spacing = dp(5)
        self.padding = [dp(10), dp(10), dp(10), dp(10)]
        
        self.init_ui()
    
    def init_ui(self):
        theme = self.settings.get_theme()
        
        scroll = ScrollView(size_hint=(1, 1))
        content = BoxLayout(orientation='vertical', spacing=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # اللغة
        lang_section = BoxLayout(orientation='vertical', size_hint=(1, None), height=dp(80))
        lang_label_text = '🌐 ' + self.settings.get_translation('language')
        lang_section.add_widget(Label(
            text=lang_label_text,
            size_hint=(1, None),
            height=dp(30),
            color=get_color_from_hex(theme['primary']),
            bold=True,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        
        lang_values = ('العربية', 'English')
        current_lang = 'العربية' if self.settings.get('language') == 'ar' else 'English'
        
        self.lang_spinner = Spinner(
            text=current_lang,
            values=lang_values,
            size_hint=(1, None),
            height=dp(40),
            background_color=get_color_from_hex(theme['surface']),
            color=get_color_from_hex(theme['text']),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.lang_spinner.bind(text=self.on_language_changed)
        lang_section.add_widget(self.lang_spinner)
        content.add_widget(lang_section)
        
        # الثيم
        theme_section = BoxLayout(orientation='vertical', size_hint=(1, None), height=dp(80))
        theme_label_text = '🎨 ' + self.settings.get_translation('theme')
        theme_section.add_widget(Label(
            text=theme_label_text,
            size_hint=(1, None),
            height=dp(30),
            color=get_color_from_hex(theme['primary']),
            bold=True,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        
        theme_names = [THEMES[t]['name'] for t in THEMES.keys()]
        self.theme_spinner = Spinner(
            text=self.settings.get_theme()['name'],
            values=theme_names,
            size_hint=(1, None),
            height=dp(40),
            background_color=get_color_from_hex(theme['surface']),
            color=get_color_from_hex(theme['text']),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        self.theme_spinner.bind(text=self.on_theme_changed)
        theme_section.add_widget(self.theme_spinner)
        content.add_widget(theme_section)
        
        # حجم الخط
        font_section = BoxLayout(orientation='vertical', size_hint=(1, None), height=dp(80))
        font_label_text = '📝 ' + self.settings.get_translation('font_size')
        font_section.add_widget(Label(
            text=font_label_text,
            size_hint=(1, None),
            height=dp(30),
            color=get_color_from_hex(theme['primary']),
            bold=True,
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        
        font_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(40))
        font_layout.add_widget(Label(
            text='12', 
            size_hint=(0.2, 1),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        
        self.font_slider = Slider(
            min=12,
            max=28,
            value=self.settings.get('font_size', 18),
            size_hint=(0.6, 1)
        )
        self.font_slider.bind(value=self.on_font_size_changed)
        font_layout.add_widget(self.font_slider)
        
        font_layout.add_widget(Label(
            text='28', 
            size_hint=(0.2, 1),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        font_section.add_widget(font_layout)
        content.add_widget(font_section)
        
        # الصوت
        sound_section = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(50))
        sound_label_text = '🔊 ' + self.settings.get_translation('enable_sounds')
        sound_label = Label(
            text=sound_label_text,
            size_hint=(0.7, 1),
            color=get_color_from_hex(theme['text']),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        sound_section.add_widget(sound_label)
        
        self.sound_switch = Switch(
            active=self.settings.get('sound_enabled', True),
            size_hint=(0.3, 1)
        )
        self.sound_switch.bind(active=self.on_sound_toggled)
        sound_section.add_widget(self.sound_switch)
        content.add_widget(sound_section)
        
        # الإشعارات
        notif_section = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(50))
        notif_label_text = '🔔 ' + self.settings.get_translation('enable_notifications')
        notif_label = Label(
            text=notif_label_text,
            size_hint=(0.7, 1),
            color=get_color_from_hex(theme['text']),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        notif_section.add_widget(notif_label)
        
        self.notif_switch = Switch(
            active=self.settings.get('notifications_enabled', True),
            size_hint=(0.3, 1)
        )
        self.notif_switch.bind(active=self.on_notifications_toggled)
        notif_section.add_widget(self.notif_switch)
        content.add_widget(notif_section)
        
        # أزرار الحفظ
        buttons = GridLayout(cols=2, spacing=dp(10), size_hint=(1, None), height=dp(60))
        
        save_text = '💾 ' + self.settings.get_translation('save_settings')
        save_btn = Button(
            text=save_text,
            background_color=get_color_from_hex(theme['secondary']),
            color=get_color_from_hex('#ffffff'),
            font_size=sp(14),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        save_btn.bind(on_press=self.save_all_settings)
        buttons.add_widget(save_btn)
        
        reset_text = '↺ ' + self.settings.get_translation('reset_default')
        reset_btn = Button(
            text=reset_text,
            background_color=get_color_from_hex(theme['warning']),
            color=get_color_from_hex('#ffffff'),
            font_size=sp(14),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        reset_btn.bind(on_press=self.reset_to_default)
        buttons.add_widget(reset_btn)
        
        content.add_widget(buttons)
        
        scroll.add_widget(content)
        self.add_widget(scroll)
    
    def on_language_changed(self, spinner, text):
        lang = 'ar' if text == 'العربية' else 'en'
        self.settings.set('language', lang)
        self.main_app.update_ui()
    
    def on_theme_changed(self, spinner, text):
        for key, theme in THEMES.items():
            if theme['name'] == text:
                self.settings.set('theme', key)
                self.main_app.update_ui()
                break
    
    def on_font_size_changed(self, slider, value):
        self.settings.set('font_size', int(value))
        self.main_app.update_ui()
    
    def on_sound_toggled(self, switch, value):
        self.settings.set('sound_enabled', value)
    
    def on_notifications_toggled(self, switch, value):
        self.settings.set('notifications_enabled', value)
    
    def save_all_settings(self, instance):
        if self.settings.save_settings():
            message = self.settings.get_translation('save_settings') + ' ✓'
            if HAS_ARABIC_SUPPORT:
                message = fix_arabic(message)
            self.show_message(message)
    
    def reset_to_default(self, instance):
        message = self.settings.get_translation('reset_default') + '؟'
        self.show_confirmation(message, self.do_reset)
    
    def do_reset(self):
        try:
            if os.path.exists(self.settings.settings_file):
                os.remove(self.settings.settings_file)
        except:
            pass
        self.settings.load_settings()
        self.main_app.update_ui()
        
        message = self.settings.get_translation('reset_default') + ' ✓'
        if HAS_ARABIC_SUPPORT:
            message = fix_arabic(message)
        self.show_message(message)
    
    def show_message(self, message):
        popup = Popup(
            title=message,
            content=Label(
                text=message,
                font_name=ARABIC_FONT if ARABIC_FONT else None
            ),
            size_hint=(0.7, 0.3)
        )
        popup.open()
    
    def show_confirmation(self, message, callback):
        if HAS_ARABIC_SUPPORT:
            message = fix_arabic(message)
        
        popup = Popup(
            title=message,
            size_hint=(0.8, 0.3)
        )
        
        content = BoxLayout(orientation='vertical', spacing=dp(10))
        content.add_widget(Label(
            text=message, 
            font_size=sp(16), 
            halign='center',
            font_name=ARABIC_FONT if ARABIC_FONT else None
        ))
        
        buttons = GridLayout(cols=2, spacing=dp(10), size_hint=(1, None), height=dp(50))
        
        yes_text = 'نعم'
        if HAS_ARABIC_SUPPORT:
            yes_text = fix_arabic(yes_text)
        
        yes_btn = Button(
            text=yes_text,
            background_color=get_color_from_hex(self.settings.get_theme()['secondary']),
            color=get_color_from_hex('#ffffff'),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        yes_btn.bind(on_press=lambda x: (callback(), popup.dismiss()))
        buttons.add_widget(yes_btn)
        
        no_text = 'لا'
        if HAS_ARABIC_SUPPORT:
            no_text = fix_arabic(no_text)
        
        no_btn = Button(
            text=no_text,
            background_color=get_color_from_hex(self.settings.get_theme()['warning']),
            color=get_color_from_hex('#ffffff'),
            font_name=ARABIC_FONT if ARABIC_FONT else None
        )
        no_btn.bind(on_press=lambda x: popup.dismiss())
        buttons.add_widget(no_btn)
        
        content.add_widget(buttons)
        popup.content = content
        popup.open()


class MultiFunctionApp(App):
    """التطبيق الرئيسي"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.settings = SettingsManager()
    
    def build(self):
        self.theme = self.settings.get_theme()
        
        # إعداد خلفية النافذة
        Window.clearcolor = get_color_from_hex(self.theme['background'])
        
        # إنشاء لوحة التبويبات
        self.tabs = TabbedPanel(
            do_default_tab=False,
            tab_height=dp(50),
            background_color=get_color_from_hex(self.theme['surface']),
            tab_pos='top_mid'
        )
        
        # إنشاء التبويبات
        self.create_tabs()
        
        return self.tabs
    
    def create_tabs(self):
        # حذف التبويبات القديمة إذا كانت موجودة
        self.tabs.clear_tabs()
        
        # إنشاء التبويبات الجديدة
        tabs_data = [
            (CalculatorTab(self.settings), '🔢'),
            (ClockTab(self.settings), '🕐'),
            (AlarmTab(self.settings), '⏰'),
            (TimerTab(self.settings), '⏱️'),
            (NotepadTab(self.settings), '📝'),
            (SettingsTab(self.settings, self), '⚙️'),
        ]
        
        for i, (widget, icon) in enumerate(tabs_data):
            tab_title = self.get_tab_title(i)
            tab_text = f"{icon} {tab_title}"
            
            tab = TabbedPanelItem(
                text=tab_text,
                background_color=get_color_from_hex(self.theme['button']),
                color=get_color_from_hex('#ffffff'),
                font_name=ARABIC_FONT if ARABIC_FONT else None
            )
            tab.add_widget(widget)
            self.tabs.add_widget(tab)
        
        # تحديث ألوان التبويبات
        self.tabs.background_color = get_color_from_hex(self.theme['surface'])
        for tab in self.tabs.tab_list:
            tab.background_color = get_color_from_hex(self.theme['button'])
            tab.color = get_color_from_hex('#ffffff')
    
    def get_tab_title(self, index):
        titles = [
            self.settings.get_translation('calculator'),
            self.settings.get_translation('clock'),
            self.settings.get_translation('alarm'),
            self.settings.get_translation('timer'),
            self.settings.get_translation('notepad'),
            self.settings.get_translation('settings'),
        ]
        return titles[index] if index < len(titles) else ''
    
    def update_ui(self):
        """تحديث واجهة المستخدم"""
        self.theme = self.settings.get_theme()
        Window.clearcolor = get_color_from_hex(self.theme['background'])
        self.create_tabs()


if __name__ == '__main__':
    print("=" * 60)
    print("تطبيق متعدد الوظائف للجوال - Calculator + Clock + Notepad + Alarm + Timer")
    print("=" * 60)
    
    if not HAS_ARABIC_SUPPORT:
        print("\n⚠  تحذير: لم يتم العثور على مكتبات تحسين العربية.")
        print("لتحسين عرض العربية، قم بتثبيت المكتبات التالية:")
        print("pip install arabic-reshaper python-bidi")
        print("أو")
        print("pip3 install arabic-reshaper python-bidi")
        print("\nبدون هذه المكتبات، قد تظهر النصوص العربية متقطعة.")
    
    if not os.path.exists('arial.ttf'):
        print("\n⚠  ملاحظة: ملف arial.ttf غير موجود بجانب البرنامج.")
        print("لتحسين عرض العربية، ضع ملف الخط العربي في نفس المجلد.")
    
    print("\n✓ جاري تشغيل التطبيق...")
    print("\n📱 المميزات المتوفرة:")
    print("  1. 🔢 آلة حاسبة متكاملة")
    print("  2. 🕐 ساعة رقمية مع التاريخ")
    print("  3. ⏰ منبه متعدد الأصوات")
    print("  4. ⏱️ مؤقت قابل للضبط")
    print("  5. 📝 مفكرة مع حفظ النصوص")
    print("  6. ⚙️ إعدادات متعددة")
    print("=" * 60)
    
    # تشغيل التطبيق
    try:
        MultiFunctionApp().run()
    except Exception as e:
        print(f"\n❌ حدث خطأ أثناء تشغيل التطبيق: {e}")
        import traceback
        traceback.print_exc()
        input("\nاضغط Enter للإغلاق...")
