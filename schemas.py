from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    default_sort_order: Optional[str]=None
    editor_font_size: Optional[int]=None
    updated_at: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    default_sort_order: Optional[str]=None
    editor_font_size: Optional[int]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Folders(BaseModel):
    user_id: Optional[int]=None
    parent_folder_id: Optional[int]=None
    name: Optional[str]=None
    sort_order: Optional[int]=None
    created_at: Optional[Any]=None


class ReadFolders(BaseModel):
    user_id: Optional[int]=None
    parent_folder_id: Optional[int]=None
    name: Optional[str]=None
    sort_order: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_body: Optional[str]=None
    version: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadNotes(BaseModel):
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_body: Optional[str]=None
    version: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class NoteTags(BaseModel):
    note_id: int
    tag_id: int
    created_at: Optional[Any]=None


class ReadNoteTags(BaseModel):
    note_id: int
    tag_id: int
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoldersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    parent_folder_id: Optional[int]=None
    name: Optional[str]=None
    sort_order: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_body: Optional[str]=None
    version: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    default_sort_order: Optional[str]=None
    editor_font_size: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    theme_preference: Optional[str]=None
    default_sort_order: Optional[str]=None
    editor_font_size: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNoteTags(BaseModel):
    note_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFolders(BaseModel):
    user_id: Optional[int]=None
    parent_folder_id: Optional[int]=None
    name: Optional[str]=None
    sort_order: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_body: Optional[str]=None
    version: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNoteTagsNoteId(BaseModel):
    note_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoldersIdQueryParams(BaseModel):
    """Query parameter validation for delete_folders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoldersIdQueryParams(BaseModel):
    """Query parameter validation for get_folders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNoteTagsNoteIdQueryParams(BaseModel):
    """Query parameter validation for get_note_tags_note_id"""
    note_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNoteTagsNoteIdQueryParams(BaseModel):
    """Query parameter validation for delete_note_tags_note_id"""
    note_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
