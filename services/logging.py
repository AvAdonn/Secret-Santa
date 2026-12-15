import logging

OWN_MODULES = ('__main__', 'handlers', 'database', 'middleware') 

def setup_logger(own_level=logging.DEBUG):
    logging.basicConfig(
        level=logging.WARNING,
        format='%(levelname)-8s | %(name)s:%(lineno)d | %(message)s'
    )
    
    for name in OWN_MODULES:
        logging.getLogger(name).setLevel(own_level)