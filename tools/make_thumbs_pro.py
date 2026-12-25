"""High-CTR thumbnails (ThumbPro). Usage: python3 make_thumbs_pro.py 44 45 ...  (old thumbnails kept as *_Thumbnail_old.jpg)"""
import json, subprocess, sys, shutil
from pathlib import Path

ROOT = Path(__file__).parent
STUDIO = ROOT / "studio"
BROWSER = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell"

# day: (folder, output file, wide?, props)
T = {
    44: ("Day_44_YT_Long_Food_Mistakes", "Leoveda_YT_Khana_Galtiyan_Thumbnail.jpg", True,
         {"title": "KHAANE KE BAAD\n*YE GALTI*\nMAT KARNA", "beat": {"vis": "o3d", "m": "stomach", "fx": "acid,warn"}, "theme": "red", "badge": "10 GALTIYAN", "big": "10"}),
    45: ("Day_45_Night_Leg_Cramps", "Leoveda_Day45_Thumbnail.jpg", False,
         {"title": "RAAT KO\n*NAS CHADHI?*\nYE KARO", "beat": {"vis": "o3d", "m": "muscle", "fx": "warn"}, "theme": "red", "badge": "10 SECOND FIX"}),
    46: ("Day_46_Snoring_Science", "Leoveda_Day46_Thumbnail.jpg", False,
         {"title": "KHARRATE =\n*KHATRA?*", "beat": {"vis": "o3d", "m": "lungs", "fx": "warn"}, "theme": "dark", "badge": "SAANS RUKTI HAI!"}),
    47: ("Day_47_Headache_Hidden_Causes", "Leoveda_Day47_Thumbnail.jpg", False,
         {"title": "SAR DARD?\n*GOLI MAT LO*\nPEHLE YE", "beat": {"vis": "o3d", "m": "brain", "fx": "warn"}, "theme": "yellow", "badge": "5 CHHUPI WAJAH"}),
    48: ("Day_48_Heart_Warning_Signs_3D", "Leoveda_Day48_Thumbnail.jpg", False,
         {"title": "HEART ATTACK\nSE *PEHLE*\nYE 5 SIGNS", "beat": {"vis": "o3d", "m": "heart", "fx": "warn"}, "theme": "red", "badge": "IGNORE MAT KARNA!"}),
    49: ("Day_49_Fatty_Liver_3D", "Leoveda_Day49_Thumbnail.jpg", False,
         {"title": "DAARU NAHI\nPHIR BHI\n*FATTY LIVER?*", "beat": {"vis": "o3d", "m": "liver", "fx": "fatty,warn"}, "theme": "yellow", "badge": "ASLI WAJAH"}),
    50: ("Day_50_Kidney_Habits_3D", "Leoveda_Day50_Thumbnail.jpg", False,
         {"title": "YE 5 AADATEIN\n*KIDNEY*\nKHARAB KARTI", "beat": {"vis": "o3d", "m": "kidney", "fx": "stone,warn"}, "theme": "dark", "badge": "ROZ KARTE HO!"}),
    51: ("Day_51_YT_Long_30Plus_Men_3D", "Leoveda_YT_30Plus_Thumbnail.jpg", True,
         {"title": "30 KE BAAD\nBODY MEIN\n*YE HOTA HAI*", "beat": {"vis": "o3d", "m": "battery", "fx": "warn", "from": 0.95, "to": 0.3, "label": "T-LEVEL"}, "theme": "dark", "badge": "10 BADLAV", "big": "30+"}),
    52: ("Day_52_Quit_Smoking_Timeline_3D", "Leoveda_Day52_Thumbnail.jpg", False,
         {"title": "CIGARETTE\nCHHODO, PHIR\n*20 MIN MEIN...*", "beat": {"vis": "o3d", "m": "lungs", "fx": "good"}, "theme": "green", "badge": "BODY KA JAADU"}),
    53: ("Day_53_Gut_Bacteria_3D", "Leoveda_Day53_Thumbnail.jpg", False,
         {"title": "PET MEIN\n*KHARBON*\nBACTERIA!", "beat": {"vis": "o3d", "m": "bacteria", "fx": "good"}, "theme": "green", "badge": "SECRET ARMY"}),
    54: ("Day_54_Cold_Drink_Body_3D", "Leoveda_Day54_Thumbnail.jpg", False,
         {"title": "1 COLD DRINK\n= *8 CHAMMACH*\nCHEENI", "beat": {"vis": "o3d", "m": "sugar", "fx": "warn"}, "theme": "yellow", "badge": "LIVER PE ASAR"}),
    55: ("Day_55_YT_Long_Belly_Fat_3D", "Leoveda_YT_Belly_Fat_Thumbnail.jpg", True,
         {"title": "PET KI CHARBI\n*KYUN NAHI*\nJAATI?", "beat": {"vis": "o3d", "m": "waist", "fx": "warn", "s3d": 0.72}, "theme": "yellow", "badge": "8 ASLI WAJAH", "big": "8"}),
    56: ("Day_56_One_Night_No_Sleep_3D", "Leoveda_Day56_Thumbnail.jpg", False,
         {"title": "1 RAAT\n*NAHI SOYE*\nTOH...", "beat": {"vis": "o3d", "m": "brain", "fx": "warn"}, "theme": "dark", "badge": "DIMAAG PE ASAR"}),
    57: ("Day_57_B12_Deficiency_3D", "Leoveda_Day57_Thumbnail.jpg", False,
         {"title": "B12 KI KAMI\nKE *6 SIGNS*", "beat": {"vis": "o3d", "m": "battery", "from": 0.15, "to": 0.15, "label": "B12 LOW"}, "theme": "red", "badge": "IGNORE MAT KARO", "big": "6"}),
    58: ("Day_58_Walk_After_Meal_3D", "Leoveda_Day58_Thumbnail.jpg", False,
         {"title": "KHAANE KE\nBAAD *10 MIN*\nWALK", "beat": {"vis": "o3d", "m": "stomach", "fx": "good"}, "theme": "green", "badge": "SUGAR KAM"}),
    59: ("Day_59_YT_Long_Morning_Mistakes_3D", "Leoveda_YT_Morning_Mistakes_Thumbnail.jpg", True,
         {"title": "SUBAH UTHTE HI\n*YE GALTI*\nMAT KARO!", "beat": {"vis": "o3d", "m": "clock", "fx": "warn", "time": "06:30"}, "theme": "red", "badge": "8 GALTIYAN", "big": "8"}),
    60: ("Day_60_High_BP_Silent_3D", "Leoveda_Day60_Thumbnail.jpg", False,
         {"title": "HIGH BP\n*CHUPCHAAP*\nMAARTA HAI", "beat": {"vis": "o3d", "m": "heart", "fx": "warn"}, "theme": "dark", "badge": "SILENT KILLER"}),
    61: ("Day_61_Knee_Pain_3D", "Leoveda_Day61_Thumbnail.jpg", False,
         {"title": "GHUTNO MEIN\n*KAT KAT?*", "beat": {"vis": "o3d", "m": "joint", "fx": "warn"}, "theme": "dark", "badge": "30 KE BAAD"}),
    62: ("Day_62_Dehydration_Signs_3D", "Leoveda_Day62_Thumbnail.jpg", False,
         {"title": "PAANI KAM?\nBODY KE\n*6 SIGNAL*", "beat": {"vis": "o3d", "m": "drop", "fx": "warn", "color": "#3B8FD9"}, "theme": "dark", "badge": "CHECK KARO"}),
    63: ("Day_63_YT_Long_Sleep_3D", "Leoveda_YT_Sleep_Thumbnail.jpg", True,
         {"title": "NEEND KYUN\n*NAHI AATI?*", "beat": {"vis": "o3d", "m": "clock", "fx": "night", "time": "02:00"}, "theme": "dark", "badge": "8 ASLI WAJAH", "big": "8"}),
    64: ("Day_64_YT_Long_Fatigue_3D", "Leoveda_YT_Fatigue_Thumbnail.jpg", True,
         {"title": "HAMESHA\n*THAKAAN?*", "beat": {"vis": "o3d", "m": "battery", "from": 0.12, "to": 0.12, "label": "ENERGY LOW"}, "theme": "dark", "badge": "8 ASLI WAJAH", "big": "8"}),
    65: ("Day_65_YT_Long_Acidity_3D", "Leoveda_YT_Acidity_Thumbnail.jpg", True,
         {"title": "ACIDITY?\n*YE GALTI*\nMAT KARO", "beat": {"vis": "o3d", "m": "stomach", "fx": "reflux,warn"}, "theme": "dark", "badge": "8 GALTIYAN", "big": "8"}),
    66: ("Day_66_YT_Long_Hairfall_3D", "Leoveda_YT_Hairfall_Thumbnail.jpg", True,
         {"title": "BAAL KYUN\n*JHAD RAHE?*", "beat": {"vis": "o3d", "m": "hair", "fx": "warn"}, "theme": "dark", "badge": "8 ASLI WAJAH", "big": "8"}),
}

for d in map(int, sys.argv[1:]):
    folder, name, wide, props = T[d]
    out = ROOT / "output" / folder / name
    old = out.with_name(out.stem + "_old.jpg")
    if out.exists() and not old.exists():
        shutil.copy(out, old)
    pj = ROOT / "output" / folder / "_thumb_pro.json"
    pj.write_text(json.dumps(props, ensure_ascii=False))
    comp = "LeovedaThumbProWide" if wide else "LeovedaThumbPro"
    subprocess.run(["npx", "--no-install", "remotion", "still", "src/index.ts", comp, str(out), f"--props={pj}", "--gl=swangle",
                    "--image-format=jpeg", "--jpeg-quality=92", f"--browser-executable={BROWSER}", "--log=error"], cwd=STUDIO, check=True,
                   stdout=subprocess.DEVNULL)
    print("thumbnail ->", out)
