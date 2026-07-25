from __future__ import annotations
import logging
from bs4 import BeautifulSoup
from missing_persons.logging_config import configure_logging
from utils.http import HttpClient
from urllib.parse import urlparse
from pathlib import Path
logger = logging.getLogger(__name__)
from missing_persons.models import SearchCriteria


class EdomexExtractor:
    def __init__(
        self,
        base_url: str,
        http_client: HttpClient,
        save_path:Path
    ) -> None:
        self._base_url = base_url
        self._http_client = http_client
        self.save_path=save_path

    def extract(self) -> BeautifulSoup | None :
        try:
            logger.info(f"Starting extraction from {self._base_url}")
            response = self._http_client.get(self._base_url)
            dominio=urlparse(response.url).hostname
            file_path=Path(f"{self.save_path}/{dominio}.html")
            soup = BeautifulSoup(response.text, "html.parser")
            
            with open(file_path,"w",encoding="utf-8") as f:
                f.write(soup.prettify())
            logger.info(f"Successfully saved HTML content to {file_path}")
        except Exception as e:
            logger.error(f"Error occurred while extracting data from {self._base_url}: {e}")
            raise

        return soup
    
    def use_html_file(self, file_path: Path) -> BeautifulSoup | None:
        try:
            logger.info(f"Using existing HTML file at {file_path}")
            with open(file_path, "r", encoding="utf-8") as f:
                soup = BeautifulSoup(f, "html.parser")
            logger.info(f"Successfully parsed HTML content from {file_path}")
        except Exception as e:
            logger.error(f"Error occurred while reading HTML file {file_path}: {e}")
            raise

        return soup

    def search_strategy(self,object_bs4:BeautifulSoup,search_criteria:SearchCriteria):

        newsletters=object_bs4.find_all(search_criteria.tag,attrs=search_criteria.attrs)

        
        return newsletters
    def deep_search(self,object_bs4:BeautifulSoup,*args:SearchCriteria):

        long=len(args)

        for i,strategy in enumerate(args):
            if i == long - 1:
                object_bs4=object_bs4.find(strategy.tag,attrs=strategy.attrs)
            else:
                object_bs4=self.search_strategy(object_bs4,strategy)
            

        return object_bs4