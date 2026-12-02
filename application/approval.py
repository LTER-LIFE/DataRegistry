"""Approval functions.

These functions support the  approval workflows for user provided datasets
-> staging into the main dataset catalog

"""

import datetime

from application.database import db_session
from application.models import Dataset, DatasetStaging
from application.transfer import transfer_dataset


def approve_staged_dataset(session: db_session, dataset_id: int) -> Dataset:
    stageddataset = session.get(DatasetStaging, dataset_id)
    if not stageddataset:
        raise ValueError("Staged dataset not found.")
    # if not stageddataset.is_validated:
    #    raise ValueError("Dataset must be validated before approval.")    TODO decide whether vsalidation beyond that already implemented is required

    dataset = transfer_dataset(session, stageddataset)

    stageddataset.is_approved = True
    stageddataset.approved_at = datetime.datetime.now(tz=datetime.UTC)
    session.commit()
    print(
        f"Migrated staged dataset {stageddataset.dataset_id} to database as {dataset.dataset_id}"
    )
