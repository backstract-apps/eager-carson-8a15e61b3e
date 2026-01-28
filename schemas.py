from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notebooks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    parent_notebook_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadNotebooks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    parent_notebook_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    notebook_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadNotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    notebook_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class NoteVersions(BaseModel):
    note_id: Optional[Union[int, float]]=None
    version_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadNoteVersions(BaseModel):
    note_id: Optional[Union[int, float]]=None
    version_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostNotebooks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    parent_notebook_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNoteVersionsId(BaseModel):
    id: Union[int, float] = Field(...)
    note_id: Optional[Union[int, float]]=None
    version_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    notebook_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    notebook_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNoteVersions(BaseModel):
    note_id: Optional[Union[int, float]]=None
    version_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotebooksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    parent_notebook_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNoteVersionsIdQueryParams(BaseModel):
    """Query parameter validation for get_note_versions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotebooksIdQueryParams(BaseModel):
    """Query parameter validation for get_notebooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNoteVersionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_note_versions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotebooksIdQueryParams(BaseModel):
    """Query parameter validation for delete_notebooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
