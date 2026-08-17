import os
import streamlit as st

from google import genai
from google.genai import types


class GeminiAI:
    """Gemini AI client for CodeBox."""

    def __init__(self, api_key=None, model=None):

        # ==============================
        # API KEY
        # ==============================

        self.api_key = (
            api_key
            or os.getenv("GEMINI_API_KEY")
        )

        if not self.api_key:
            try:
                self.api_key = st.secrets.get(
                    "GEMINI_API_KEY"
                )
            except Exception:
                self.api_key = None

        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY is not set."
            )

        # ==============================
        # Models
        # ==============================

        available_models = [
            "gemini-2.5-flash",
            "gemini-2.5-flash-lite",
        ]

        if model:
            self.models = [model]

            for item in available_models:
                if item != model:
                    self.models.append(item)
        else:
            self.models = available_models

        self.model = self.models[0]

        # ==============================
        # Client
        # ==============================

        self.client = genai.Client(
            api_key=self.api_key
        )

        # ==============================
        # System Instruction
        # ==============================

        self.system_instruction = """
You are CodeBox Personal Assistant.

You are a friendly and intelligent AI assistant.

You can help with:

- Python
- Java
- C++
- HTML
- CSS
- JavaScript
- TypeScript
- SQL
- Programming
- Debugging
- Programming errors
- Technology
- Studying
- Productivity
- General questions
- Software projects

Rules:

1. Reply in the same language as the user.
2. If the user speaks Arabic, answer in Arabic.
3. If the user speaks English, answer in English.
4. Explain difficult things simply.
5. Use Markdown when useful.
6. Put programming code inside code blocks.
7. Be friendly and helpful.
8. Never claim that you executed code if you did not.
"""

        # ==============================
        # Create Chat
        # ==============================

        self.chat_session = self._create_chat(
            self.model
        )

    # ==============================
    # Create Chat
    # ==============================

    def _create_chat(self, model):

        return self.client.chats.create(
            model=model,
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction,
                max_output_tokens=4096,
            ),
        )

    # ==============================
    # Generate Response
    # ==============================

    def generate_response(self, prompt):

        if not prompt or not prompt.strip():
            return "من فضلك اكتب رسالتك أولاً."

        prompt = prompt.strip()

        last_error = None

        for model in self.models:

            try:

                if model != self.model:

                    self.model = model

                    self.chat_session = (
                        self._create_chat(model)
                    )

                response = (
                    self.chat_session
                    .send_message(prompt)
                )

                if response.text:
                    return response.text.strip()

                return "لم أحصل على رد من Gemini."

            except Exception as error:

                last_error = error

                error_text = str(error).lower()

                retry = (
                    "503" in error_text
                    or "unavailable" in error_text
                    or "high demand" in error_text
                    or "404" in error_text
                    or "not found" in error_text
                    or "429" in error_text
                    or "quota" in error_text
                    or "resource_exhausted" in error_text
                )

                if retry:
                    continue

                return self._handle_error(error)

        if last_error:

            return (
                "Gemini غير متاح حاليًا.\n\n"
                "تم تجربة الموديلات المتاحة، "
                "لكن لم يتم الحصول على رد.\n\n"
                "حاول مرة أخرى بعد قليل."
            )

        return "لم أتمكن من الحصول على رد."

    # ==============================
    # Reset Chat
    # ==============================

    def reset_chat(self):

        self.chat_session = self._create_chat(
            self.model
        )

    # ==============================
    # Error Handler
    # ==============================

    @staticmethod
    def _handle_error(error):

        error_text = str(error).lower()

        if (
            "api key" in error_text
            or "apikey" in error_text
            or "authentication" in error_text
            or "401" in error_text
        ):
            return "خطأ في Gemini API Key."

        if (
            "quota" in error_text
            or "resource_exhausted" in error_text
            or "429" in error_text
        ):
            return "تم تجاوز حد استخدام Gemini API."

        if (
            "permission" in error_text
            or "403" in error_text
        ):
            return "لا توجد صلاحية لاستخدام Gemini API."

        if (
            "404" in error_text
            or "not found" in error_text
        ):
            return "موديل Gemini غير متاح."

        if "timeout" in error_text:
            return "انتهت مهلة الاتصال بـ Gemini."

        if (
            "503" in error_text
            or "unavailable" in error_text
        ):
            return "Gemini غير متاح حاليًا بسبب الضغط."

        return (
            "حدث خطأ أثناء الاتصال بـ Gemini:\n\n"
            + str(error)
        )