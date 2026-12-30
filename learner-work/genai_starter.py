"""Local prompt and retrieval exercise. No model or cloud service is called."""
import argparse
import re
import unittest


def build_prompt(role, goal, context, format_):
    parts = [("نقش", role), ("هدف", goal), ("زمینه", context), ("قالب", format_)]
    if any(not value.strip() for _, value in parts):
        raise ValueError("All prompt parts are required")
    return "\n".join(f"{label}: {value.strip()}" for label, value in parts)


def words(text):
    return set(re.findall(r"\w+", text.replace("ي", "ی").replace("ك", "ک")))


def retrieve(question, documents, limit=2):
    query = words(question)
    ranked = sorted(
        ((len(query & words(doc)), i, doc) for i, doc in enumerate(documents)),
        key=lambda item: (-item[0], item[1]),
    )
    return [doc for score, _, doc in ranked[:max(0, limit)] if score > 0]


class StarterTests(unittest.TestCase):
    def test_prompt(self):
        self.assertIn("هدف", build_prompt("مدرس", "توضیح", "مبتدی", "فهرست"))

    def test_missing_part(self):
        with self.assertRaises(ValueError):
            build_prompt("", "توضیح", "مبتدی", "فهرست")

    def test_retrieval(self):
        self.assertEqual(retrieve("پایتون", ["تصویر", "آموزش پایتون"]), ["آموزش پایتون"])
        self.assertEqual(retrieve("نامرتبط", ["تصویر"]), [])


def demo():
    print(build_prompt("مدرس فارسی", "توضیح مدل زبانی", "مخاطب مبتدی است", "سه نکته کوتاه"))
    docs = ["پایتون زبانی برای برنامه‌نویسی است.", "مدل زبانی از متن آموزش می‌بیند."]
    print("\nمتن‌های مرتبط:")
    for doc in retrieve("مدل زبانی", docs):
        print("-", doc)
    print("بازیابی با واژه مشترک انجام شد. این نمونه مدل زبانی اجرا نمی‌کند.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        unittest.main(argv=["genai_starter.py"])
    else:
        demo()
