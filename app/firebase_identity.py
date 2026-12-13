import os
import time
from functools import partial
from threading import local
from typing import Optional

import requests
from cachecontrol import CacheControl
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from google.auth import exceptions
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token


bearer = HTTPBearer(auto_error=False)
thread_state = local()


def require_firebase_uid(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer),
) -> str:
    unauthorized = HTTPException(
        status_code=401,
        detail="Sessão Firebase ausente ou inválida",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if credentials is None or len(credentials.credentials) > 8192:
        raise unauthorized

    project_id = os.environ.get("FIREBASE_PROJECT_ID")
    if not project_id:
        raise HTTPException(503, "Autenticação indisponível")

    if not hasattr(thread_state, "request"):
        session = CacheControl(requests.Session())
        thread_state.request = partial(google_requests.Request(session=session), timeout=5)

    try:
        claims = id_token.verify_firebase_token(
            credentials.credentials, thread_state.request, audience=project_id
        )
    except exceptions.TransportError as exc:
        raise HTTPException(503, "Autenticação indisponível") from exc
    except (ValueError, exceptions.GoogleAuthError) as exc:
        raise unauthorized from exc

    uid = claims.get("sub")
    auth_time = claims.get("auth_time")
    if (
        claims.get("iss") != f"https://securetoken.google.com/{project_id}"
        or not isinstance(uid, str)
        or not 1 <= len(uid) <= 128
        or type(auth_time) is not int
        or not 0 < auth_time <= time.time()
    ):
        raise unauthorized
    return uid
