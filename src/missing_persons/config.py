from __future__ import annotations
import logging
logger=logging.getLogger(__name__)

import json
from pathlib import Path
from typing import Type, TypeVar, Any

T = TypeVar('T')

class DispatchConfig:
    def __init__(self,file_path :Path):
        self.file_path = file_path
        self.config : dict ={}


    def load_config(self) -> None:
        if self.file_path.exists():
            try:
                with open(self.file_path,"r",encoding="utf-8") as file:
                    self.config=json.load(file)

            except json.JSONDecodeError as e:
                logger.critical(f"Incorrect JSON format in file {self.file_path}: {e}")
                raise
            
    def get(self, key: str) -> Any:
        return self.config[key]

    def get_model(self, section: str, model: Type[T]) -> T:
        data = self.config[section]
        return model(**data)

