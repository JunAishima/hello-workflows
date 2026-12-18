from prefect import task, flow, get_run_logger

CATALOG_NAME = "tst"


@task
def log_completion(dry_run=False):
    logger = get_run_logger()
    logger.info(f"Complete! dry_run: {dry_run}")


@flow
def end_of_run_workflow(stop_doc, api_key=None, dry_run=False):
    logger = get_run_logger()
    logger.info("Hello, world!")
    return True
