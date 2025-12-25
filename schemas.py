from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    manager_id: Optional[int]=None
    name: Optional[str]=None
    workflow_states: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProjects(BaseModel):
    manager_id: Optional[int]=None
    name: Optional[str]=None
    workflow_states: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Bugs(BaseModel):
    project_id: Optional[int]=None
    reporter_id: Optional[int]=None
    assignee_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBugs(BaseModel):
    project_id: Optional[int]=None
    reporter_id: Optional[int]=None
    assignee_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Attachments(BaseModel):
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAttachments(BaseModel):
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutProjectsId(BaseModel):
    id: int = Field(...)
    manager_id: Optional[int]=None
    name: Optional[str]=None
    workflow_states: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBugs(BaseModel):
    project_id: Optional[int]=None
    reporter_id: Optional[int]=None
    assignee_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBugsId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    reporter_id: Optional[int]=None
    assignee_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttachments(BaseModel):
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    manager_id: Optional[int]=None
    name: Optional[str]=None
    workflow_states: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttachmentsId(BaseModel):
    id: int = Field(...)
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    bug_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBugsIdQueryParams(BaseModel):
    """Query parameter validation for get_bugs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBugsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bugs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttachmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attachments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttachmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_attachments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
