from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def post_notebooks(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostNotebooks,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    parent_notebook_id: Union[int, float] = raw_data.parent_notebook_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "parent_notebook_id": parent_notebook_id,
    }
    new_notebooks = models.Notebooks(**record_to_be_added)
    db.add(new_notebooks)
    db.commit()
    # db.refresh(new_notebooks)
    notebooks_inserted_record = new_notebooks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_inserted_record": notebooks_inserted_record},
    }
    return res


async def get_notes(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Notes)

    notes_all = query.all()
    notes_all = (
        [new_data.to_dict() for new_data in notes_all] if notes_all else notes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_all": notes_all},
    }
    return res


async def get_users(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_note_versions(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.NoteVersions)

    note_versions_all = query.all()
    note_versions_all = (
        [new_data.to_dict() for new_data in note_versions_all]
        if note_versions_all
        else note_versions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_versions_all": note_versions_all},
    }
    return res


async def get_note_versions_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.NoteVersions)
    query = query.filter(and_(models.NoteVersions.id == id))

    note_versions_one = query.first()

    note_versions_one = (
        (
            note_versions_one.to_dict()
            if hasattr(note_versions_one, "to_dict")
            else vars(note_versions_one)
        )
        if note_versions_one
        else note_versions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_versions_one": note_versions_one},
    }
    return res


async def get_notebooks_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Notebooks)
    query = query.filter(and_(models.Notebooks.id == id))

    notebooks_one = query.first()

    notebooks_one = (
        (
            notebooks_one.to_dict()
            if hasattr(notebooks_one, "to_dict")
            else vars(notebooks_one)
        )
        if notebooks_one
        else notebooks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_one": notebooks_one},
    }
    return res


async def get_users_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_note_versions_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutNoteVersionsId,
):
    id: Union[int, float] = raw_data.id
    note_id: Union[int, float] = raw_data.note_id
    version_number: Union[int, float] = raw_data.version_number
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.NoteVersions)
    query = query.filter(and_(models.NoteVersions.id == id))
    note_versions_edited_record = query.first()

    if note_versions_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "note_id": note_id,
            "created_at_dt": created_at_dt,
            "version_number": version_number,
        }.items():
            setattr(note_versions_edited_record, key, value)

        db.commit()

        # db.refresh(note_versions_edited_record)

        note_versions_edited_record = (
            note_versions_edited_record.to_dict()
            if hasattr(note_versions_edited_record, "to_dict")
            else vars(note_versions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_versions_edited_record": note_versions_edited_record},
    }
    return res


async def delete_note_versions_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.NoteVersions)
    query = query.filter(and_(models.NoteVersions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        note_versions_deleted = record_to_delete.to_dict()
    else:
        note_versions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_versions_deleted": note_versions_deleted},
    }
    return res


async def get_notebooks(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Notebooks)

    notebooks_all = query.all()
    notebooks_all = (
        [new_data.to_dict() for new_data in notebooks_all]
        if notebooks_all
        else notebooks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_all": notebooks_all},
    }
    return res


async def delete_users_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_notes(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostNotes,
):
    user_id: Union[int, float] = raw_data.user_id
    notebook_id: Union[int, float] = raw_data.notebook_id
    title: str = raw_data.title
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "content": content,
        "user_id": user_id,
        "notebook_id": notebook_id,
        "created_at_dt": created_at_dt,
    }
    new_notes = models.Notes(**record_to_be_added)
    db.add(new_notes)
    db.commit()
    # db.refresh(new_notes)
    notes_inserted_record = new_notes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_inserted_record": notes_inserted_record},
    }
    return res


async def put_notes_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutNotesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    notebook_id: Union[int, float] = raw_data.notebook_id
    title: str = raw_data.title
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Notes)
    query = query.filter(and_(models.Notes.id == id))
    notes_edited_record = query.first()

    if notes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "content": content,
            "user_id": user_id,
            "notebook_id": notebook_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(notes_edited_record, key, value)

        db.commit()

        # db.refresh(notes_edited_record)

        notes_edited_record = (
            notes_edited_record.to_dict()
            if hasattr(notes_edited_record, "to_dict")
            else vars(notes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_edited_record": notes_edited_record},
    }
    return res


async def post_note_versions(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostNoteVersions,
):
    note_id: Union[int, float] = raw_data.note_id
    version_number: Union[int, float] = raw_data.version_number
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "note_id": note_id,
        "created_at_dt": created_at_dt,
        "version_number": version_number,
    }
    new_note_versions = models.NoteVersions(**record_to_be_added)
    db.add(new_note_versions)
    db.commit()
    # db.refresh(new_note_versions)
    note_versions_inserted_record = new_note_versions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_versions_inserted_record": note_versions_inserted_record},
    }
    return res


async def delete_notebooks_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Notebooks)
    query = query.filter(and_(models.Notebooks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notebooks_deleted = record_to_delete.to_dict()
    else:
        notebooks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_deleted": notebooks_deleted},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_notebooks_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutNotebooksId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    parent_notebook_id: Union[int, float] = raw_data.parent_notebook_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Notebooks)
    query = query.filter(and_(models.Notebooks.id == id))
    notebooks_edited_record = query.first()

    if notebooks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "parent_notebook_id": parent_notebook_id,
        }.items():
            setattr(notebooks_edited_record, key, value)

        db.commit()

        # db.refresh(notebooks_edited_record)

        notebooks_edited_record = (
            notebooks_edited_record.to_dict()
            if hasattr(notebooks_edited_record, "to_dict")
            else vars(notebooks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notebooks_edited_record": notebooks_edited_record},
    }
    return res


async def delete_notes_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Notes)
    query = query.filter(and_(models.Notes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notes_deleted = record_to_delete.to_dict()
    else:
        notes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_deleted": notes_deleted},
    }
    return res


async def get_notes_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Notes)
    query = query.filter(and_(models.Notes.id == id))

    notes_one = query.first()

    notes_one = (
        (notes_one.to_dict() if hasattr(notes_one, "to_dict") else vars(notes_one))
        if notes_one
        else notes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_one": notes_one},
    }
    return res


async def post_image(
    request: Request, db: Session, resources: ResourceManager, document: UploadFile
):

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info(
        "resource_storage_dae1ea7560fd44b396d3e2665020f363"
    )
    api_base_path = resources.get_api_base_path(resource_type)

    # Stream file without loading into memory
    await document.seek(0)  # Reset file pointer
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = f"folder/{document.filename}"

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={
                "file": (
                    upload_params.get("object_key", document.filename),
                    document.file,
                    document.content_type,
                )
            },
            params=upload_params,
        )
        response_data = upload_response.json()
    image_upload = response_data.get("value", response_data)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"image_upload": image_upload},
    }
    return res
