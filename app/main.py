"""Main entry module"""

import os, uvicorn, pytest
from app.factory import create_app

from app.Logger.logs import spike_logger

spike_logger()
app = create_app()


def main():
    uvicorn.run(app, host="0.0.0.0", port=8000)


def dev():
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)


def test():
    os.environ["APP_ENV"] = "test"
    pytest.main(
        [
            "-s",
            "-vv",
        ]
    )


def test_cov():
    pytest.main(["-vv", "-s", "--cov=." "--cov-report=xml:coverage.xml"])
