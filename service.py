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
from datetime import datetime
from datetime import datetime
from datetime import datetime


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


async def get_jhgfdsa(request: Request, db: Session, q1: str, q2: str):
    header_h1: str = request.headers.get("header-h1")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"h1": "header_h1", "q1": q1, "q2": q2},
    }
    return res


async def post_ddd(
    request: Request,
    db: Session,
    raw_data: schemas.PostDdd,
):
    date_1: str = raw_data.date_1
    date_2: str = raw_data.date_2

    try:
        # Validate input is not None
        if date_1 is None:
            raise ValueError(f"Input date string cannot be None")

        # Validate input is a string
        if not isinstance(date_1, str):
            raise TypeError(f"Input must be a string, got {type(date_1).__name__}")

        # Validate string is not empty
        if not date_1.strip():
            raise ValueError(f"Input date string cannot be empty")

        # Parse the datetime
        c1 = datetime.strptime(date_1, "%Y-%m-%d")
    except ValueError as e:
        raise ValueError(
            f"Cannot parse date string '{str(date_1)}' with format '%Y-%m-%d': {str(e)}"
        )
    except TypeError as e:
        raise TypeError(f"Invalid input type: {str(e)}")
    except Exception as e:
        raise Exception(f"Error parsing datetime: {str(e)}")

    try:
        # Validate input is not None
        if date_2 is None:
            raise ValueError(f"Input date string cannot be None")

        # Validate input is a string
        if not isinstance(date_2, str):
            raise TypeError(f"Input must be a string, got {type(date_2).__name__}")

        # Validate string is not empty
        if not date_2.strip():
            raise ValueError(f"Input date string cannot be empty")

        # Parse the datetime
        c2 = datetime.strptime(date_2, "%Y-%m-%d")
    except ValueError as e:
        raise ValueError(
            f"Cannot parse date string '{str(date_2)}' with format '%Y-%m-%d': {str(e)}"
        )
    except TypeError as e:
        raise TypeError(f"Invalid input type: {str(e)}")
    except Exception as e:
        raise Exception(f"Error parsing datetime: {str(e)}")

    try:
        # Validate date_one is not None
        if c2 is None:
            raise ValueError("date_one cannot be None")

        # Handle date_one: convert to datetime if it's a string
        if isinstance(c2, str):
            _date_one_dt = datetime.strptime(c2, "%Y-%m-%d")
        elif isinstance(c2, datetime):
            _date_one_dt = c2
        else:
            raise TypeError(
                f"date_one must be a string or datetime object, got {type(c2).__name__}"
            )

        # Validate date_two is not None
        if c1 is None:
            raise ValueError("date_two cannot be None")

        # Handle date_two: convert to datetime if it's a string
        if isinstance(c1, str):
            _date_two_dt = datetime.strptime(c1, "%Y-%m-%d")
        elif isinstance(c1, datetime):
            _date_two_dt = c1
        else:
            raise TypeError(
                f"date_two must be a string or datetime object, got {type(c1).__name__}"
            )

        # Calculate the difference
        differ_asd = _date_one_dt - _date_two_dt

    except ValueError as e:
        raise ValueError(f"Error parsing or calculating dates: {str(e)}")
    except TypeError as e:
        raise TypeError(f"Invalid date type: {str(e)}")
    except Exception as e:
        raise Exception(f"Unexpected error in time difference calculation: {str(e)}")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"c1": c1, "c2": c2, "d1": date_1, "d2": date_2, "differ": differ_asd},
    }
    return res
