import logging
import sys

# Configuring the parent
def setup_logging(level:int = logging.INFO):
    logging.basicConfig(
        level= level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
        force = True
    )

# Creates a child logger 
def get_logger(name:str)-> logging.Logger:
    return logging.getLogger(name)

"""
By default in Python, every child logger inherits its formatting, 
log level, and output handler from the Root Logger automatically—even
 though the two functions never directly call each other in your code.

"""