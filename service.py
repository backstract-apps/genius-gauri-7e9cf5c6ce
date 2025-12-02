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


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_notes(db: Session):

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


async def get_tags(db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
    }
    return res


async def get_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def get_users_id(db: Session, id: int):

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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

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


async def put_folders_id(db: Session, raw_data: schemas.PutFoldersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    parent_folder_id: int = raw_data.parent_folder_id
    name: str = raw_data.name
    sort_order: int = raw_data.sort_order
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Folders)
    query = query.filter(and_(models.Folders.id == id))
    folders_edited_record = query.first()

    if folders_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at": created_at,
            "sort_order": sort_order,
            "parent_folder_id": parent_folder_id,
        }.items():
            setattr(folders_edited_record, key, value)

        db.commit()
        db.refresh(folders_edited_record)

        folders_edited_record = (
            folders_edited_record.to_dict()
            if hasattr(folders_edited_record, "to_dict")
            else vars(folders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"folders_edited_record": folders_edited_record},
    }
    return res


async def delete_folders_id(db: Session, id: int):

    query = db.query(models.Folders)
    query = query.filter(and_(models.Folders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        folders_deleted = record_to_delete.to_dict()
    else:
        folders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"folders_deleted": folders_deleted},
    }
    return res


async def put_tags_id(db: Session, raw_data: schemas.PutTagsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()
        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def get_note_tags(db: Session):

    query = db.query(models.NoteTags)

    note_tags_all = query.all()
    note_tags_all = (
        [new_data.to_dict() for new_data in note_tags_all]
        if note_tags_all
        else note_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_tags_all": note_tags_all},
    }
    return res


async def delete_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res


async def post_notes(db: Session, raw_data: schemas.PostNotes):
    user_id: int = raw_data.user_id
    folder_id: int = raw_data.folder_id
    title: str = raw_data.title
    content_body: str = raw_data.content_body
    version: int = raw_data.version
    is_deleted: int = raw_data.is_deleted
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "version": version,
        "folder_id": folder_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "content_body": content_body,
    }
    new_notes = models.Notes(**record_to_be_added)
    db.add(new_notes)
    db.commit()
    db.refresh(new_notes)
    notes_inserted_record = new_notes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notes_inserted_record": notes_inserted_record},
    }
    return res


async def get_folders_id(db: Session, id: int):

    query = db.query(models.Folders)
    query = query.filter(and_(models.Folders.id == id))

    folders_one = query.first()

    folders_one = (
        (
            folders_one.to_dict()
            if hasattr(folders_one, "to_dict")
            else vars(folders_one)
        )
        if folders_one
        else folders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"folders_one": folders_one},
    }
    return res


async def delete_notes_id(db: Session, id: int):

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


async def get_note_tags_note_id(db: Session, note_id: int):

    query = db.query(models.NoteTags)
    query = query.filter(and_(models.NoteTags.note_id == note_id))

    note_tags_one = query.first()

    note_tags_one = (
        (
            note_tags_one.to_dict()
            if hasattr(note_tags_one, "to_dict")
            else vars(note_tags_one)
        )
        if note_tags_one
        else note_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_tags_one": note_tags_one},
    }
    return res


async def get_user_settings_id(db: Session, id: int):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    user_settings_one = query.first()

    user_settings_one = (
        (
            user_settings_one.to_dict()
            if hasattr(user_settings_one, "to_dict")
            else vars(user_settings_one)
        )
        if user_settings_one
        else user_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_one": user_settings_one},
    }
    return res


async def delete_note_tags_note_id(db: Session, note_id: int):

    query = db.query(models.NoteTags)
    query = query.filter(and_(models.NoteTags.note_id == note_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        note_tags_deleted = record_to_delete.to_dict()
    else:
        note_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_tags_deleted": note_tags_deleted},
    }
    return res


async def post_user_settings(db: Session, raw_data: schemas.PostUserSettings):
    user_id: int = raw_data.user_id
    theme_preference: str = raw_data.theme_preference
    default_sort_order: str = raw_data.default_sort_order
    editor_font_size: int = raw_data.editor_font_size
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "user_id": user_id,
        "updated_at": updated_at,
        "editor_font_size": editor_font_size,
        "theme_preference": theme_preference,
        "default_sort_order": default_sort_order,
    }
    new_user_settings = models.UserSettings(**record_to_be_added)
    db.add(new_user_settings)
    db.commit()
    db.refresh(new_user_settings)
    user_settings_inserted_record = new_user_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_inserted_record": user_settings_inserted_record},
    }
    return res


async def put_user_settings_id(db: Session, raw_data: schemas.PutUserSettingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    theme_preference: str = raw_data.theme_preference
    default_sort_order: str = raw_data.default_sort_order
    editor_font_size: int = raw_data.editor_font_size
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))
    user_settings_edited_record = query.first()

    if user_settings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "updated_at": updated_at,
            "editor_font_size": editor_font_size,
            "theme_preference": theme_preference,
            "default_sort_order": default_sort_order,
        }.items():
            setattr(user_settings_edited_record, key, value)

        db.commit()
        db.refresh(user_settings_edited_record)

        user_settings_edited_record = (
            user_settings_edited_record.to_dict()
            if hasattr(user_settings_edited_record, "to_dict")
            else vars(user_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_edited_record": user_settings_edited_record},
    }
    return res


async def get_user_settings(db: Session):

    query = db.query(models.UserSettings)

    user_settings_all = query.all()
    user_settings_all = (
        [new_data.to_dict() for new_data in user_settings_all]
        if user_settings_all
        else user_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_all": user_settings_all},
    }
    return res


async def get_notes_id(db: Session, id: int):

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


async def post_note_tags(db: Session, raw_data: schemas.PostNoteTags):
    note_id: int = raw_data.note_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "tag_id": tag_id,
        "note_id": note_id,
        "created_at": created_at,
    }
    new_note_tags = models.NoteTags(**record_to_be_added)
    db.add(new_note_tags)
    db.commit()
    db.refresh(new_note_tags)
    note_tags_inserted_record = new_note_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_tags_inserted_record": note_tags_inserted_record},
    }
    return res


async def get_users(db: Session):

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


async def post_tags(db: Session, raw_data: schemas.PostTags):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"name": name, "user_id": user_id, "created_at": created_at}
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
    }
    return res


async def get_folders(db: Session):

    query = db.query(models.Folders)

    folders_all = query.all()
    folders_all = (
        [new_data.to_dict() for new_data in folders_all] if folders_all else folders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"folders_all": folders_all},
    }
    return res


async def post_folders(db: Session, raw_data: schemas.PostFolders):
    user_id: int = raw_data.user_id
    parent_folder_id: int = raw_data.parent_folder_id
    name: str = raw_data.name
    sort_order: int = raw_data.sort_order
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "created_at": created_at,
        "sort_order": sort_order,
        "parent_folder_id": parent_folder_id,
    }
    new_folders = models.Folders(**record_to_be_added)
    db.add(new_folders)
    db.commit()
    db.refresh(new_folders)
    folders_inserted_record = new_folders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"folders_inserted_record": folders_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def put_notes_id(db: Session, raw_data: schemas.PutNotesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    folder_id: int = raw_data.folder_id
    title: str = raw_data.title
    content_body: str = raw_data.content_body
    version: int = raw_data.version
    is_deleted: int = raw_data.is_deleted
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Notes)
    query = query.filter(and_(models.Notes.id == id))
    notes_edited_record = query.first()

    if notes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "version": version,
            "folder_id": folder_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "content_body": content_body,
        }.items():
            setattr(notes_edited_record, key, value)

        db.commit()
        db.refresh(notes_edited_record)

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


async def put_note_tags_note_id(db: Session, raw_data: schemas.PutNoteTagsNoteId):
    note_id: int = raw_data.note_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.NoteTags)
    query = query.filter(and_(models.NoteTags.note_id == note_id))
    note_tags_edited_record = query.first()

    if note_tags_edited_record:
        for key, value in {
            "tag_id": tag_id,
            "note_id": note_id,
            "created_at": created_at,
        }.items():
            setattr(note_tags_edited_record, key, value)

        db.commit()
        db.refresh(note_tags_edited_record)

        note_tags_edited_record = (
            note_tags_edited_record.to_dict()
            if hasattr(note_tags_edited_record, "to_dict")
            else vars(note_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"note_tags_edited_record": note_tags_edited_record},
    }
    return res


async def delete_user_settings_id(db: Session, id: int):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_settings_deleted = record_to_delete.to_dict()
    else:
        user_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_deleted": user_settings_deleted},
    }
    return res
