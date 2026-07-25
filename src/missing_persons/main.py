import logging
from pathlib import Path
from missing_persons.paths import  Paths

from missing_persons.logging_config import configure_logging
from utils.http import HttpClient
from missing_persons.config import DispatchConfig
from missing_persons.models import ReconnectionStrategy
from extractors.edomex import EdomexExtractor
from missing_persons.models import SearchCriteria
import argparse


def main():
    Pth=Paths()
    Pth.initialize()

    configure_logging(
        log_level=logging.INFO,
        log_file=Path(Pth.LOGS_DIR / "missing_persons.log"),
    )

    logger = logging.getLogger(__name__)
    logger.info("Starting the ETL process for missing persons data.")


    Dispatch=DispatchConfig(Pth.json_config_file)
    Dispatch.load_config()
    client = HttpClient(Dispatch.get_model("reconnection_strategy", ReconnectionStrategy))
    
    edomex_extractor = EdomexExtractor(Dispatch.get("url_edomex"), client,Pth.HTML_DIR)
    
    parser=argparse.ArgumentParser()
    parser.add_argument('--skip-scrape',action='store_true',help='Skip the scraping step and use existing HTML files.')
    args = parser.parse_args()
    if not args.skip_scrape:
        edomex_extractor.extract()
    else:
        logger.info("Skipping the scraping step as per the provided argument. Using existing HTML files.")
        edomex_html_file = Path(Pth.HTML_DIR / "cobupem.edomex.gob.mx.html")
        soup = edomex_extractor.use_html_file(edomex_html_file)
        search_criteria1 = Dispatch.get_model("newsletter_criteria_edomex", SearchCriteria)
        search_criteria2 = Dispatch.get_model("newsletter_criteria_edomex_1", SearchCriteria)
        search_criteria3 = Dispatch.get_model("newsletter_criteria_edomex_2", SearchCriteria )       
        r=edomex_extractor.deep_search(soup,search_criteria1,search_criteria2,search_criteria3)
        print(r)
if __name__ == "__main__":
    main()
    #r=document.querySelectorAll("div.accordion-collapse.collapse")[0]