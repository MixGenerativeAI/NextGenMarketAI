"""This module defines the `populate_db` command for populating the database with seed data."""
from typing import List

import anyio
import typer

from aibackend.management.seed_data import (
    BusinessAddressLoader,
    BusinessDetailsLoader,
    BusinessFinanceLogLoader,
    CategoryLoader,
    SubcategoryLoader,
    UserAddressLoader,
    UserLoader,
)

app = typer.Typer()

DATA_LOADERS: List = [
    UserLoader,
    UserAddressLoader,
    CategoryLoader,
    SubcategoryLoader,
    BusinessDetailsLoader,
    BusinessAddressLoader,
    BusinessFinanceLogLoader,
]


@app.command("populate-db")
def populate_db() -> None:
    """
    Populate the database with seed data.

    This command iterates over the DATA_LOADERS list, instantiating each
    loader class and calling its run method to populate the database
    with the relevant data.

    The function is designed to be run asynchronously using anyio.
    """

    async def _inner() -> None:
        """
        Inner function to populate the database with seed data.

        This function iterates over the DATA_LOADERS list, instantiating each
        loader class and calling its run method to populate the database
        with the relevant data.

        This function is designed to be run asynchronously using anyio.
        """
        for loader_cls in DATA_LOADERS:
            loader = loader_cls()
            await loader.run()

    anyio.run(_inner)
