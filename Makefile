.PHONY: run stop restart

# Имя скрипта
SCRIPT = 2048.py

# Команда для запуска
RUN_CMD = python3 $(SCRIPT)

# Имя процесса для поиска (без пути)
PROCESS_NAME = $(SCRIPT)

run:
	@echo "Запускаю $(SCRIPT)..."
	$(RUN_CMD)

stop:
	@echo "Пытаюсь остановить $(PROCESS_NAME)..."
	@-pkill -f "$(PROCESS_NAME)" || echo "Процесс не найден или уже остановлен."

restart: stop run
	@echo "Перезапуск завершён."

# Цель по умолчанию — restart
default: restart

