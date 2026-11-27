import re
from functools import lru_cache
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline

VISION_MODEL = "facebook/detr-resnet-50"
AUDIO_MODEL = "openai/whisper-base"
TRANSLATION_MODEL = "facebook/nllb-200-distilled-600M"
CLASSIFIER_MODEL = "facebook/bart-large-mnli"

NLLB_LANG_CODES = {
    "es": "spa_Latn",
    "fr": "fra_Latn",
    "de": "deu_Latn",
    "en": "eng_Latn",
}

DEPARTMENT_DESCRIPTIONS = {
    "plumbing, water leaks, broken faucets, electrical, air conditioning, and physical repairs": "Maintenance",
    "room cleaning, dirty bed sheets, towels, and housekeeping": "Housekeeping",
    "television, Wi-Fi internet, and electronic devices": "IT Support",
    "reception, room keycards, safe box, and guest check-in": "Front Desk",
}
HYPOTHESIS_TEMPLATE = "This hotel guest incident requires {}."


@lru_cache(maxsize=1)
def _get_vision_pipeline():
    return pipeline("object-detection", model=VISION_MODEL)


@lru_cache(maxsize=1)
def _get_audio_pipeline():
    return pipeline("automatic-speech-recognition", model=AUDIO_MODEL)


@lru_cache(maxsize=1)
def _get_translation_components():
    tokenizer = AutoTokenizer.from_pretrained(TRANSLATION_MODEL)
    model = AutoModelForSeq2SeqLM.from_pretrained(TRANSLATION_MODEL)
    return tokenizer, model


@lru_cache(maxsize=1)
def _get_classifier_pipeline():
    return pipeline("zero-shot-classification", model=CLASSIFIER_MODEL)


def detect_objects(image_path: str, threshold: float = 0.75) -> str:
    if not image_path:
        return ""
    detector = _get_vision_pipeline()
    raw_results = detector(image_path, threshold=threshold)
    if not raw_results:
        return ""

    best_scores = {}
    for item in raw_results:
        label = item["label"]
        score = float(item["score"])
        if score > best_scores.get(label, 0.0):
            best_scores[label] = score

    return ", ".join(f"{label} ({score:.2f})" for label, score in best_scores.items())


def transcribe_audio(audio_path: str, language: str = "es") -> str:
    if not audio_path:
        return ""
    transcriber = _get_audio_pipeline()
    result = transcriber(
        audio_path,
        generate_kwargs={"language": language, "task": "transcribe"},
    )
    return result["text"].strip()


def translate_to_english(text: str, source_lang: str) -> str:
    if not text or not text.strip():
        return ""
    if source_lang == "en" or source_lang not in NLLB_LANG_CODES:
        return text.strip()

    tokenizer, model = _get_translation_components()
    tokenizer.src_lang = NLLB_LANG_CODES[source_lang]
    inputs = tokenizer(text.strip(), return_tensors="pt", truncation=True)
    generated = model.generate(
        **inputs,
        forced_bos_token_id=tokenizer.convert_tokens_to_ids("eng_Latn"),
        max_new_tokens=256,
    )
    return tokenizer.batch_decode(generated, skip_special_tokens=True)[0].strip()


def build_unified_text(image_detection: str, english_text: str) -> str:
    parts = []
    if image_detection and image_detection.strip():
        clean_objects = re.sub(r"\s*\(\d+\.\d+\)", "", image_detection).strip()
        parts.append(f"Detected objects in room: {clean_objects}.")
    if english_text and english_text.strip():
        parts.append(f"Guest report: {english_text.strip()}")
    return " ".join(parts)


def classify_incident(unified_text: str, threshold: float = 0.45) -> tuple[str, float]:
    if not unified_text or not unified_text.strip():
        return "Manual Review", 0.0

    classifier = _get_classifier_pipeline()
    result = classifier(
        unified_text,
        candidate_labels=list(DEPARTMENT_DESCRIPTIONS.keys()),
        hypothesis_template=HYPOTHESIS_TEMPLATE,
    )

    top_desc = result["labels"][0]
    top_dept = DEPARTMENT_DESCRIPTIONS[top_desc]
    top_score = round(float(result["scores"][0]), 4)

    assigned_dept = top_dept if top_score >= threshold else f"Manual Review ({top_dept}?)"
    return assigned_dept, top_score


def process_incident(
    image_path: str | None = None,
    audio_path: str | None = None,
    language: str = "es",
    threshold: float = 0.45,
) -> dict:
    """Runs the full multimodal pipeline and returns fields ready for Incident."""
    image_detection = detect_objects(image_path) if image_path else ""
    audio_transcription = transcribe_audio(audio_path, language=language) if audio_path else ""
    english_report = translate_to_english(audio_transcription, source_lang=language)

    unified_text = build_unified_text(image_detection, english_report)
    department, confidence = classify_incident(unified_text, threshold=threshold)

    return {
        "image_detection": image_detection,
        "audio_transcription": audio_transcription,
        "unified_text": unified_text,
        "department": department,
        "confidence": confidence,
    }