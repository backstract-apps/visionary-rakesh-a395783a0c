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
        return datetime.now()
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


async def get_bugs(db: Session):

    query = db.query(models.Bugs)

    bugs_all = query.all()
    bugs_all = [new_data.to_dict() for new_data in bugs_all] if bugs_all else bugs_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bugs_all": bugs_all},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    manager_id: int = raw_data.manager_id
    name: str = raw_data.name
    workflow_states: str = raw_data.workflow_states
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "manager_id": manager_id,
            "created_at_dt": created_at_dt,
            "workflow_states": workflow_states,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()

        # db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_bugs_id(db: Session, id: int):

    query = db.query(models.Bugs)
    query = query.filter(and_(models.Bugs.id == id))

    bugs_one = query.first()

    bugs_one = (
        (bugs_one.to_dict() if hasattr(bugs_one, "to_dict") else vars(bugs_one))
        if bugs_one
        else bugs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bugs_one": bugs_one},
    }
    return res


async def post_bugs(db: Session, raw_data: schemas.PostBugs):
    project_id: int = raw_data.project_id
    reporter_id: int = raw_data.reporter_id
    assignee_id: int = raw_data.assignee_id
    title: str = raw_data.title
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "project_id": project_id,
        "assignee_id": assignee_id,
        "reporter_id": reporter_id,
        "created_at_dt": created_at_dt,
    }
    new_bugs = models.Bugs(**record_to_be_added)
    db.add(new_bugs)
    db.commit()
    # db.refresh(new_bugs)
    bugs_inserted_record = new_bugs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bugs_inserted_record": bugs_inserted_record},
    }
    return res


async def put_bugs_id(db: Session, raw_data: schemas.PutBugsId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    reporter_id: int = raw_data.reporter_id
    assignee_id: int = raw_data.assignee_id
    title: str = raw_data.title
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Bugs)
    query = query.filter(and_(models.Bugs.id == id))
    bugs_edited_record = query.first()

    if bugs_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "project_id": project_id,
            "assignee_id": assignee_id,
            "reporter_id": reporter_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(bugs_edited_record, key, value)

        db.commit()

        # db.refresh(bugs_edited_record)

        bugs_edited_record = (
            bugs_edited_record.to_dict()
            if hasattr(bugs_edited_record, "to_dict")
            else vars(bugs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bugs_edited_record": bugs_edited_record},
    }
    return res


async def delete_bugs_id(db: Session, id: int):

    query = db.query(models.Bugs)
    query = query.filter(and_(models.Bugs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bugs_deleted = record_to_delete.to_dict()
    else:
        bugs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bugs_deleted": bugs_deleted},
    }
    return res


async def get_attachments(db: Session):

    query = db.query(models.Attachments)

    attachments_all = query.all()
    attachments_all = (
        [new_data.to_dict() for new_data in attachments_all]
        if attachments_all
        else attachments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_all": attachments_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "username": username,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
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


async def post_attachments(db: Session, raw_data: schemas.PostAttachments):
    bug_id: int = raw_data.bug_id
    user_id: int = raw_data.user_id
    file_path: str = raw_data.file_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "bug_id": bug_id,
        "user_id": user_id,
        "file_path": file_path,
        "created_at_dt": created_at_dt,
    }
    new_attachments = models.Attachments(**record_to_be_added)
    db.add(new_attachments)
    db.commit()
    # db.refresh(new_attachments)
    attachments_inserted_record = new_attachments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_inserted_record": attachments_inserted_record},
    }
    return res


async def delete_attachments_id(db: Session, id: int):

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attachments_deleted = record_to_delete.to_dict()
    else:
        attachments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_deleted": attachments_deleted},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    bug_id: int = raw_data.bug_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "bug_id": bug_id,
        "content": content,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    # db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "username": username,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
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


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    manager_id: int = raw_data.manager_id
    name: str = raw_data.name
    workflow_states: str = raw_data.workflow_states
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "manager_id": manager_id,
        "created_at_dt": created_at_dt,
        "workflow_states": workflow_states,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    # db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def get_attachments_id(db: Session, id: int):

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))

    attachments_one = query.first()

    attachments_one = (
        (
            attachments_one.to_dict()
            if hasattr(attachments_one, "to_dict")
            else vars(attachments_one)
        )
        if attachments_one
        else attachments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_one": attachments_one},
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


async def put_attachments_id(db: Session, raw_data: schemas.PutAttachmentsId):
    id: int = raw_data.id
    bug_id: int = raw_data.bug_id
    user_id: int = raw_data.user_id
    file_path: str = raw_data.file_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))
    attachments_edited_record = query.first()

    if attachments_edited_record:
        for key, value in {
            "id": id,
            "bug_id": bug_id,
            "user_id": user_id,
            "file_path": file_path,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(attachments_edited_record, key, value)

        db.commit()

        # db.refresh(attachments_edited_record)

        attachments_edited_record = (
            attachments_edited_record.to_dict()
            if hasattr(attachments_edited_record, "to_dict")
            else vars(attachments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_edited_record": attachments_edited_record},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    bug_id: int = raw_data.bug_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "bug_id": bug_id,
            "content": content,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()

        # db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res
