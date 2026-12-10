import logging
import sys


class Logger:
    """Сервис для логирования. Отвечает только за логи, не за Allure."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """Настройка логгера (один раз)"""
        self.logger = logging.getLogger("PrestaShopTests")
        self.logger.setLevel(logging.DEBUG)
        
        # Формат для логов
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Обработчик для консоли (только INFO и выше)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        # Обработчик для файла (все уровни)
        file_handler = logging.FileHandler("tests.log", encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)
    
    def info(self, message: str):
        """Логирование информационных сообщений (значимые действия)"""
        self.logger.info(message)
    
    def debug(self, message: str):
        """Логирование отладочных сообщений (технические детали)"""
        self.logger.debug(message)
    
    def warning(self, message: str):
        """Логирование предупреждений"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Логирование ошибок"""
        self.logger.error(message)


# Создаем глобальный экземпляр для использования во всем проекте
logger = Logger()