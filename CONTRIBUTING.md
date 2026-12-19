# Участие в проекте / Contributing

## Русский

Спасибо за желание улучшить MonkeySwitch2. Основная цель — точная, воспроизводимая и юридически аккуратная документация.

### Что можно добавлять

- исправления команд, путей, версий и ссылок;
- уточнения существующих инструкций;
- результаты совместимости с точной версией игры, frontend, host и memory profile;
- улучшения перевода и навигации;
- проверки документации без внешних зависимостей, где это возможно.

### Что нельзя добавлять

- `prod.keys`, значения ключей, `keys.bin` и другие секреты;
- игры, firmware, updates, DLC, NCA или дампы защищённых данных;
- ссылки на пиратские ресурсы и источники ключей;
- чужой код, изображения, логотипы или текст без права на распространение;
- личные данные, локальные пути и неотредактированные журналы;
- непроверенные утверждения, поданные как гарантированная совместимость.

### Правила изменений

1. Обновляйте русскую и английскую версии одновременно.
2. Используйте относительные ссылки внутри репозитория.
3. Явно разделяйте **проверено**, **документировано** и **экспериментально**.
4. Не заменяйте закреплённые версии без отдельного обоснования.
5. Не добавляйте опасные команды с реальными идентификаторами дисков.
6. Не копируйте лицензионные тексты сторонних проектов без необходимости; ссылка на официальный источник предпочтительнее.
7. Перед отправкой выполните:

   ```bash
   python3 tools/validate_docs.py
   git diff --check
   ```

### Отчёты о совместимости

Используйте **Issues → New issue → Compatibility report / Отчёт о совместимости**. Двуязычная форма находится в [`.github/ISSUE_TEMPLATE/compatibility.yml`](.github/ISSUE_TEMPLATE/compatibility.yml). Она требует указать версии, host, loader, память и отдельно отметить menu, gameplay, save и reload. Не прикладывайте ключи, приватные журналы или защищённые файлы.

Отправляя изменение, вы соглашаетесь с его распространением по [MIT License](LICENSE). Вы должны обладать правом публиковать предлагаемый материал. Лицензия MonkeySwitch2 не распространяется на сторонние проекты, упомянутые в документации.

Дополнительные правила для агентов: [AGENTS.md](AGENTS.md). Правовые уведомления: [NOTICE.md](NOTICE.md).

## English

Thank you for improving MonkeySwitch2. The goal is accurate, reproducible, and legally careful documentation.

### Accepted contributions

- fixes to commands, paths, versions, and links;
- clarifications of existing instructions;
- compatibility results with exact game, frontend, host, and memory-profile versions;
- translation and navigation improvements;
- documentation checks without external dependencies where practical.

### Prohibited contributions

- `prod.keys`, key values, `keys.bin`, and other secrets;
- games, firmware, updates, DLC, NCA files, or protected-data dumps;
- links to piracy resources or key sources;
- third-party code, images, logos, or text without distribution rights;
- personal data, local paths, and unsanitized logs;
- unverified claims presented as guaranteed compatibility.

### Change rules

1. Update Russian and English versions together.
2. Use relative links for repository content.
3. Clearly distinguish **Verified**, **Documented**, and **Experimental**.
4. Do not replace pinned versions without a separate rationale.
5. Do not add destructive commands containing real disk identifiers.
6. Do not copy third-party license texts unnecessarily; prefer links to official sources.
7. Run before submitting:

   ```bash
   python3 tools/validate_docs.py
   git diff --check
   ```

### Compatibility reports

Use **Issues → New issue → Compatibility report / Отчёт о совместимости**. The bilingual form is defined in [`.github/ISSUE_TEMPLATE/compatibility.yml`](.github/ISSUE_TEMPLATE/compatibility.yml). It requires versions, host, loader, memory, and separate menu/gameplay/save/reload results. Never attach keys, private logs, or protected files.

By submitting a change, you agree to distribute it under the [MIT License](LICENSE). You must have the right to publish the submitted material. The MonkeySwitch2 license does not apply to third-party projects referenced by the documentation.

Additional agent rules: [AGENTS.md](AGENTS.md). Legal notices: [NOTICE.md](NOTICE.md).
