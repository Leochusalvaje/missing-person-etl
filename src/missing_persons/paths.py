import logging
logger=logging.getLogger(__name__)
from pathlib import Path

class Paths:
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    LOGS_DIR: Path = BASE_DIR / "logs"
    DATA_DIR: Path = BASE_DIR / "data"
    RAW_DIR: Path = DATA_DIR / "raw"
    IMAGES_DIR: Path = DATA_DIR / "images"
    SRC_DIR: Path = BASE_DIR / "src"
    MISSING_PERSONS_DIR: Path = SRC_DIR / "missing_persons"
    EXTRACTORS_DIR: Path = MISSING_PERSONS_DIR / "extractors"
    UTILS_DIR: Path = MISSING_PERSONS_DIR / "utils"
    PREPROCESSED_DIR: Path = DATA_DIR / "preprocessed"
    HTML_DIR: Path = DATA_DIR / "html"
    json_config_file: Path = BASE_DIR / "config"/"settings.json"


    def initialize(self) -> None:
        directories = [
            self.LOGS_DIR,
            self.DATA_DIR,
            self.RAW_DIR,
            self.HTML_DIR,
            self.IMAGES_DIR,
            self.SRC_DIR,
            self.MISSING_PERSONS_DIR,
            self.EXTRACTORS_DIR,
            self.UTILS_DIR,
            self.PREPROCESSED_DIR
        ]

        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
        
        try:
            if self.json_config_file.exists():
                logger.info(f"Config file already exists at: {self.json_config_file}")
        except FileNotFoundError as e:
            logger.critical(f"File not found: {self.json_config_file} {e}")
            raise