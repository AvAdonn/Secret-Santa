from fluent_compiler.bundle import FluentBundle
from fluentogram import FluentTranslator, TranslatorHub


def create_translator_hub() -> TranslatorHub:
    translator_uk = FluentTranslator(
        locale='uk',
        translator=FluentBundle.from_files(
            locale='uk-UA',
            filenames=['locales/uk.ftl']
        )
    )
    translator_en = FluentTranslator(
            locale='en',
            translator=FluentBundle.from_files(
                locale='en-US',
                filenames=['locales/uk.ftl']
            )
        )
    translator_ru = FluentTranslator(
            locale='ru',
            translator=FluentBundle.from_files(
                locale='ru-RU',
                filenames=['locales/uk.ftl']
            )
        )
    hub = TranslatorHub(
        locales_map={
            'uk': ('uk', 'en'),
            'en': ('en', 'en'),
            'ru': ('ru', 'en')
        },
        translators=[translator_uk, translator_en, translator_ru],
        root_locale='uk'
    )
    
    return hub