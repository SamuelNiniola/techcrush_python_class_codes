# Logging
#  Do more research and watch videos on logging

#The logging module provides a flexible way to log messages

import logging

logging.basicConfig(
  filename="app.log",                                     # Log file name
  level=logging.ERROR,                                    # Log all levels DEBUG and above
  format="%(asctime)s - %(levelname)s - %(message)s"      # Logging formats
)


# logging.info ("This is an info message")
# logging.error("This is an error message")


# Note these Logging Levels
# Level - Purpose
# DEBUG -       Detailed infomation for debugging.
# INFO  -       General information about execution.
# WARNING -     A serious issus occured.
# CRITICAL      A severe error causing program crash


# Writing Logs to a File
# logging.basicConfig(filename="./app.log", level=logging.INFO)
# logging.info("Program Started")
# logging.warning("This ia a warning")
# logging.error("An error occured")


def greet():
    logging.critical("Program started")

    for i in range(10):
        print(i)
    logging.critical("Program finished")

greet()