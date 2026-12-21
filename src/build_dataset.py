import re
from pathlib import Path
import duckdb

DATA_DIR = Path("data")
DB_PATH = Path("prison_banned_books.duckdb")

HEALTH_KEYWORDS = {
    "medical_reference": [
        "anatomy", "medical", "first aid", "disease", "diabetes", "hiv", "aids",
        "std", "sti", "sexually transmitted disease", "sexually transmitted infection",
        "nutrition", "nursing", "symptom", "pharmacology", "public health",
        "doctor", "nurse", "practitioner", "medicine",
    ],
    "mental_health": [
        "depression", "anxiety", "ptsd", "trauma", "bipolar", "schizophrenia",
        "grief", "coping", "suicide", "mindfulness", "wellness", "neurodivergent",
        "self harm", "self-harm", "mental health",
    ],
    "addiction_recovery": [
        "addiction", "recovery", "sobriety", "12 step", "12-step", "alcoholics",
        "narcotics", "substance abuse", "substance use", "rehab", "opioid",
        "opiod", "detox", "withdrawal", "harm reduction",
    ],
    "psychology": [
        "psychology", "counseling", "cbt", "cognitive", "behavior", "behaviour",
        "attachment", "personality", "self-help", "self help", "neuroscience",
        "therapy", "therapist",
    ],
    "lgbtq_health": [
        "transgender", "gender dysphoria", "gender-affirming", "queer", "lgbt",
        "lgbtq", "lesbian", "bisexual", "nonbinary", "non-binary", "hrt",
        "hormone", "sexual health",
    ],
}

VAGUE_PATTERNS = [
    r"\bsecurity\b", r"\bthreat\b", r"\bsafety\b", r"\bpolicy\b",
    r"\bdiscretionary\b", r"\bunacceptable\b", r"\bcontraband\b",
]

